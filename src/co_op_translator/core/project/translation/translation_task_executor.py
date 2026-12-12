from __future__ import annotations

import asyncio
import logging
from functools import partial

from co_op_translator.utils.common.task_utils import run_tasks_concurrently
from co_op_translator.utils.common.progress import get_progress_reporter

logger = logging.getLogger(__name__)


class TranslationTaskExecutorMixin:
    async def process_api_requests_parallel(self, tasks, task_desc) -> list:
        """Execute multiple API requests concurrently with controlled parallelism.

        Uses a queue system to manage API requests efficiently while providing
        progress feedback.

        Args:
            tasks: List of task functions to execute
            task_desc: Description for progress display

        Returns:
            List of results from completed tasks
        """
        if not tasks:  # No tasks to process
            logger.warning("No tasks available for processing.")
            return []

        reporter = get_progress_reporter()
        with reporter.task(task_desc, total=len(tasks), unit="request") as progress_bar:

            async def execute(task):
                try:
                    if asyncio.iscoroutine(task):
                        return await task
                    if asyncio.iscoroutinefunction(task):
                        return await task()
                    return await asyncio.to_thread(task)
                except Exception:
                    logger.exception("Error processing image translation task")
                    return None
                finally:
                    progress_bar.update(1)

            try:
                return await run_tasks_concurrently(
                    [partial(execute, task) for task in tasks],
                    concurrency=getattr(self, "concurrency", 5),
                )
            finally:
                # Cancellation can leave queued, pre-created coroutines unstarted.
                for task in tasks:
                    if asyncio.iscoroutine(task):
                        task.close()

    async def process_api_requests_sequential(
        self,
        tasks,
        task_desc,
        file_names=None,
        file_info=None,
        stage_key: str | None = None,
    ) -> list:
        """Execute API requests one at a time in sequence.

        Ensures requests are processed in order while providing progress feedback.

        Args:
            tasks: List of task functions to execute
            task_desc: Description for progress display

        Returns:
            List of results from completed tasks
        """
        return await self._process_text_requests(
            tasks, task_desc, file_names, file_info, stage_key, concurrency=1
        )

    async def process_text_requests(
        self,
        tasks,
        task_desc,
        file_names=None,
        file_info=None,
        stage_key: str | None = None,
        *,
        unit: str = "request",
    ) -> list:
        """Execute text translations with the configured concurrency limit."""
        return await self._process_text_requests(
            tasks,
            task_desc,
            file_names,
            file_info,
            stage_key,
            concurrency=self.concurrency,
            unit=unit,
        )

    async def _process_text_requests(
        self,
        tasks,
        task_desc,
        file_names,
        file_info,
        stage_key,
        *,
        concurrency: int,
        unit: str = "request",
    ) -> list:
        if not tasks:
            return []

        reporter = get_progress_reporter()
        with reporter.task(
            task_desc, total=len(tasks), unit=unit, stage_key=stage_key
        ) as progress_bar:

            async def process_task(i, task):
                # Show current file name in progress bar if available
                current_path = None
                current_language = None
                if file_info and i < len(file_info):
                    current_path, current_language = file_info[i]
                    progress_bar.file_started(current_path, current_language)
                if file_names and i < len(file_names):
                    file_name = file_names[i]
                    progress_bar.set_detail(f"Current: {file_name}")

                # Execute task and get result
                try:
                    result = await task()
                except Exception as exc:
                    if current_path is not None:
                        progress_bar.file_failed(
                            current_path, current_language, message=str(exc)
                        )
                    raise

                # Update progress bar
                # Other workers may have changed the displayed file while awaiting.
                if current_path is not None:
                    progress_bar.language = current_language
                    progress_bar.set_detail(f"Current: {current_path}")
                progress_bar.update(1)
                if current_path is not None:
                    if result:
                        progress_bar.file_completed(current_path, current_language)
                    else:
                        progress_bar.file_failed(
                            current_path,
                            current_language,
                            message=f"Failed to process {current_path}",
                        )

                # Reset description after completion if needed
                progress_bar.set_description(task_desc)
                return result

            return await run_tasks_concurrently(
                [partial(process_task, i, task) for i, task in enumerate(tasks)],
                concurrency,
            )
