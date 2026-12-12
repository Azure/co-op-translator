# Multi-stage build for Co‑op Translator
# Builder stage: verify upstream artifacts before building local wheels
FROM python:3.13-slim@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7 AS builder

ENV PIP_NO_CACHE_DIR=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# System deps required for build steps
RUN apt-get update \
 && apt-get install -y --no-install-recommends \
    build-essential \
    python3-dev \
    curl \
    git \
 && rm -rf /var/lib/apt/lists/*

COPY requirements-build.txt requirements.txt ./
RUN python -m pip install --require-hashes -r requirements-build.txt
RUN python -m pip wheel --require-hashes --no-deps -r requirements.txt -w /wheels

COPY pyproject.toml README.md ./
COPY src ./src
# Locally built wheels can have different hashes from the source archives.
RUN python -m build --no-isolation --wheel --outdir /wheels \
 && cd /wheels \
 && sha256sum *.whl | awk '{ print "/wheels/" $2 " --hash=sha256:" $1 }' > install.txt

# Runtime stage: minimal image with just runtime libs and the package wheel
FROM python:3.13-slim@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7 AS runtime

ENV PIP_NO_CACHE_DIR=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/usr/local/bin:${PATH}"

# Install minimal runtime system libraries required by some imaging libs (opencv, pillow)
RUN apt-get update \
 && apt-get install -y --no-install-recommends \
    libgl1 \
    libglib2.0-0 \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /work
VOLUME ["/work"]

# Verify and install only the builder's wheels, without retaining the wheelhouse.
RUN --mount=type=bind,from=builder,source=/wheels,target=/wheels \
    python -m pip install --no-index --require-hashes --no-deps -r /wheels/install.txt \
 && python -m pip check

# Default entrypoint to the primary CLI; override with --entrypoint for other commands
ENTRYPOINT ["translate"]
CMD ["--help"]

# Example runs (documentation only):
# docker run --rm -it --env-file .env -v ${PWD}:/work IMAGE_TAG translate -l "fr es" -md
# docker run --rm -it --env-file .env -v ${PWD}:/work --entrypoint migrate-links IMAGE_TAG -l "all" -y

