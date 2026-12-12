"""
This module contains utility functions for handling images.
Functions include saving and loading bounding boxes, drawing text on images, and plotting images with bounding boxes.
"""

from io import BytesIO
import os
import logging
import json
import re
import cv2
import khatt
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageStat
from co_op_translator.config.font_config import FontConfig
from co_op_translator.utils.common.file_utils import get_filename_and_extension
from co_op_translator.config.constants import (
    RGB_IMAGE_EXTENSIONS,
    RGBA_IMAGE_EXTENSIONS,
    WEBP_EXTENSION,
)

logger = logging.getLogger(__name__)

# Letters of the right-to-left scripts (Arabic, Persian, Urdu, Hebrew). They join and
# run right to left, which Pillow only does when it has Raqm, so khatt draws them.
_RTL_LETTERS = re.compile("[\u0590-\u08ff\ufb1d-\ufdff\ufe70-\ufefc]")

_COMPARISON_TITLE_HEIGHT = 32
_COMPARISON_PADDING = 8


def _prepare_image_for_display(image):
    """Flatten an image onto white while preserving its visible transparency."""
    foreground = image.convert("RGBA")
    background = Image.new("RGBA", foreground.size, "white")
    return Image.alpha_composite(background, foreground).convert("RGB")


def _create_image_comparison(
    left_image,
    right_image,
    left_title,
    right_title,
):
    """Create a labeled side-by-side image for debugging displays."""
    left = _prepare_image_for_display(left_image)
    right = _prepare_image_for_display(right_image)
    font = ImageFont.load_default()
    left_title_box = font.getbbox(left_title)
    right_title_box = font.getbbox(right_title)
    left_title_width = left_title_box[2] - left_title_box[0]
    right_title_width = right_title_box[2] - right_title_box[0]
    left_panel_width = max(left.width, left_title_width + 2 * _COMPARISON_PADDING)
    right_panel_width = max(right.width, right_title_width + 2 * _COMPARISON_PADDING)
    comparison = Image.new(
        "RGB",
        (
            left_panel_width + right_panel_width,
            max(left.height, right.height) + _COMPARISON_TITLE_HEIGHT,
        ),
        "white",
    )
    comparison.paste(
        left,
        ((left_panel_width - left.width) // 2, _COMPARISON_TITLE_HEIGHT),
    )
    comparison.paste(
        right,
        (
            left_panel_width + (right_panel_width - right.width) // 2,
            _COMPARISON_TITLE_HEIGHT,
        ),
    )

    draw = ImageDraw.Draw(comparison)
    draw.text(
        ((left_panel_width - left_title_width) // 2, _COMPARISON_PADDING),
        left_title,
        fill="black",
        font=font,
    )
    draw.text(
        (
            left_panel_width + (right_panel_width - right_title_width) // 2,
            _COMPARISON_PADDING,
        ),
        right_title,
        fill="black",
        font=font,
    )
    return comparison


def _show_image_comparison(
    left_image,
    right_image,
    left_title,
    right_title,
):
    comparison = _create_image_comparison(
        left_image,
        right_image,
        left_title,
        right_title,
    )
    comparison.show(title="Image comparison")


def save_optimized_image(image, output_path):
    """
    Save an image with optimized compression settings based on file format.

    For WebP files: Uses quality=90 for excellent compression with minimal quality loss
                   (25-35% smaller than PNG, visually near-lossless)
    For PNG files: Uses maximum lossless compression (optimize=True, compress_level=9)
    For JPEG files: Uses quality=85 with optimization for good balance of size/quality

    This can reduce file sizes significantly, which is crucial for large-scale
    translation projects with thousands of images.

    Args:
        image (PIL.Image.Image): The PIL Image object to save.
        output_path (str or Path): The destination path for the saved image.
    """
    from pathlib import Path

    output_path = Path(output_path)
    suffix = output_path.suffix.lower()

    # Ensure image is in a compatible mode for the output format
    if suffix == ".webp":
        # WebP: Excellent compression with near-lossless quality
        # Quality 90 provides great balance between size and visual quality
        # method=6 uses slowest but best compression
        if image.mode == "RGBA":
            image.save(output_path, format="WEBP", quality=90, method=6)
        else:
            # Convert to RGB if not RGBA (WebP supports both)
            image.save(output_path, format="WEBP", quality=90, method=6)
    elif suffix == ".png":
        # PNG: Lossless compression - optimize encoder and use max compression level
        image.save(output_path, optimize=True, compress_level=9)
    elif suffix in {".jpg", ".jpeg"}:
        # JPEG: Lossy compression - quality 85 is visually near-lossless
        # Convert RGBA to RGB for JPEG (doesn't support transparency)
        if image.mode == "RGBA":
            image = image.convert("RGB")
        image.save(output_path, quality=85, optimize=True)
    else:
        # Fallback for other formats
        image.save(output_path)

    logger.debug(f"Saved optimized image to {output_path}")


def save_bounding_boxes(image_path, bounding_boxes):
    """
    Save bounding boxes and confidence scores to a JSON file.

    Args:
        image_path (str): Path to the image file.
        bounding_boxes (list): List of bounding boxes and text data.
    """
    base_name = os.path.basename(image_path)
    name, _ = os.path.splitext(base_name)
    output_dir = "./bounding_boxes"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, f"{name}.json")

    with open(output_path, "w", encoding="utf-8") as json_file:
        json.dump(bounding_boxes, json_file, ensure_ascii=False, indent=4)


def load_bounding_boxes(json_path):
    """
    Load bounding boxes and confidence scores from a JSON file.

    Args:
        json_path (str): Path to the JSON file.

    Returns:
        list: List of bounding boxes and text data.
    """
    with open(json_path, "r", encoding="utf-8") as json_file:
        return json.load(json_file)


def image_png_bytes(image_path):
    """Send the same pixel grid the renderer uses, including WebP/GIF inputs."""
    stream = BytesIO()
    with Image.open(image_path) as source:
        mode = (
            "RGBA"
            if source.mode in {"RGBA", "LA"} or "transparency" in source.info
            else "RGB"
        )
        frame = source.convert(mode)
        # Do not let EXIF orientation rotate OCR independently of the renderer.
        frame.info.clear()
        frame.save(stream, format="PNG")
    return stream.getvalue()


def group_bounding_boxes(original_boxes):
    """
    Group bounding boxes into paragraphs based on x-coordinate proximity.

    Args:
        original_boxes (list): Flat list of bounding box dictionaries

    Returns:
        list: List of grouped bounding boxes (list of lists)
    """
    if not original_boxes:
        return []

    grouped = []
    current_group = [original_boxes[0]]

    for box in original_boxes[1:]:
        prev_x = current_group[-1]["bounding_box"][0]
        curr_x = box["bounding_box"][0]

        if abs(curr_x - prev_x) <= 5:
            current_group.append(box)
        else:
            grouped.append(current_group)
            current_group = [box]

    grouped.append(current_group)
    return grouped


def adjust_bg_color(bg_color, factor=0.05):
    avg = sum(bg_color) / 3
    if avg >= 128:
        # For bright colors, reduce each channel by a percentage.
        return tuple(max(int(c * (1 - factor)), 0) for c in bg_color)
    else:
        # For dark colors, increase each channel towards 255 by a percentage.
        return tuple(min(int(c + (255 - c) * factor), 255) for c in bg_color)


def pad_text_image_to_target_aspect(text_img, target_aspect, alignment):
    """
    Pad the text image to approach the target aspect ratio.

    If the text image is too wide (current_aspect > target_aspect), vertical
    padding is added. If it is too narrow, horizontal padding is added according
    to the effective alignment.
    """
    h, w = text_img.shape[:2]
    current_aspect = w / h if h > 0 else 1
    if abs(current_aspect - target_aspect) < 1e-2:
        return text_img

    if current_aspect > target_aspect:
        # Text is too wide: add vertical padding.
        desired_height = int(round(w / target_aspect))
        pad_total = desired_height - h
        pad_top = pad_total // 2
        pad_bottom = pad_total - pad_top
        padded = cv2.copyMakeBorder(
            text_img, pad_top, pad_bottom, 0, 0, cv2.BORDER_CONSTANT, value=[0, 0, 0, 0]
        )
    else:
        # Text is too narrow: add horizontal padding.
        desired_width = int(round(h * target_aspect))
        pad_total = desired_width - w
        if alignment == "left":
            pad_left = 0
            pad_right = pad_total
        elif alignment == "right":
            pad_left = pad_total
            pad_right = 0
        else:  # center
            pad_left = pad_total // 2
            pad_right = pad_total - pad_left
        padded = cv2.copyMakeBorder(
            text_img, 0, 0, pad_left, pad_right, cv2.BORDER_CONSTANT, value=[0, 0, 0, 0]
        )
    return padded


def get_dominant_color(image, bounding_box, palette_size=16):
    """
    Get the dominant (colour occurring with the highest pixel frequency) of a bounding box area in the image.

    Args:
        image (PIL.Image.Image): The image object.
        bounding_box (list): The bounding box coordinates.
        palette_size (int): The size of the color palette to reduce the image to.

    Returns:
        tuple: The dominant color (R, G, B).
    """
    cropped_image = image.crop(
        (
            min(bounding_box[::2]),
            min(bounding_box[1::2]),
            max(bounding_box[::2]),
            max(bounding_box[1::2]),
        )
    )

    # Crop, resize and use the palette to identify the dominant colour
    cropped_image.thumbnail((400, 400))
    paletted = cropped_image.convert("P", palette=Image.ADAPTIVE, colors=palette_size)
    palette = paletted.getpalette()
    color_counts = sorted(paletted.getcolors(), reverse=True)
    palette_index = color_counts[0][1]
    dominant_color = palette[palette_index * 3 : palette_index * 3 + 3]

    return tuple(dominant_color), cropped_image


def get_average_color(image, bounding_box):
    """
    Get the average color of a bounding box area in the image.

    Args:
        image (PIL.Image.Image): The image object.
        bounding_box (list): The bounding box coordinates.

    Returns:
        tuple: The average color (R, G, B).
    """
    mask = Image.new("L", image.size, 0)
    draw = ImageDraw.Draw(mask)
    pts = [
        (bounding_box[i], bounding_box[i + 1]) for i in range(0, len(bounding_box), 2)
    ]
    draw.polygon(pts, fill=255)
    stat = ImageStat.Stat(image, mask)
    avg_color = tuple(int(x) for x in stat.mean[:3])
    return avg_color


def get_text_color(bg_color):
    """
    Determine the grayscale color for text based on background color.

    Args:
        bg_color (tuple): Background color (R, G, B).

    Returns:
        tuple: Text color (R, G, B).
    """
    luminance = (0.299 * bg_color[0] + 0.587 * bg_color[1] + 0.114 * bg_color[2]) / 255
    return (0, 0, 0) if luminance > 0.5 else (255, 255, 255)


def warp_image_to_bounding_box(text_img_array, bounding_box, image_width, image_height):
    """
    Apply a perspective warp to a text image so it fits a (possibly rotated)
    bounding box. The text image is first resized to the rectangle defined by
    the bounding box geometry, then warped.
    """
    pts = np.array(bounding_box, dtype=np.float32).reshape(4, 2)
    # Compute destination width and height.
    widthA = np.linalg.norm(pts[0] - pts[1])
    widthB = np.linalg.norm(pts[2] - pts[3])
    maxWidth = max(int(widthA), int(widthB))
    heightA = np.linalg.norm(pts[0] - pts[3])
    heightB = np.linalg.norm(pts[1] - pts[2])
    maxHeight = max(int(heightA), int(heightB))
    src_pts = np.float32([[0, 0], [maxWidth, 0], [maxWidth, maxHeight], [0, maxHeight]])
    # Resize the padded text image to the computed rectangle.
    resized_text = cv2.resize(text_img_array, (maxWidth, maxHeight))
    matrix = cv2.getPerspectiveTransform(src_pts, pts)
    warped = cv2.warpPerspective(
        resized_text, matrix, (image_width, image_height), flags=cv2.INTER_LINEAR
    )
    return warped


def _shaping_options(text, font):
    """khatt options for text in font, or None when Pillow should draw it.

    Text with right-to-left letters is drawn by khatt, the same with or without Raqm.
    ASCII letters it has no glyphs for come from the 'en' mapped font, like the
    dual-font rendering below.
    """
    font_file = getattr(font, "path", None)
    if not (text and _RTL_LETTERS.search(text) and isinstance(font_file, str)):
        return None
    try:
        fallback = [FontConfig().get_font_path("en")]
    except Exception:
        fallback = []
    return {"font": font_file, "size_px": font.size, "fallback_fonts": fallback}


def get_text_bbox(text, font):
    """
    Measure text drawn at (0, 0), like ImageDraw.textbbox.

    Args:
        text (str): The text to measure.
        font (PIL.ImageFont.ImageFont): The font it is drawn with.

    Returns:
        tuple: (left, top, right, bottom) in pixels.
    """
    options = _shaping_options(text, font)
    if options:
        return khatt.text_bbox(text, **options)
    return ImageDraw.Draw(Image.new("RGBA", (1, 1))).textbbox((0, 0), text, font=font)


def _draw_shaped_text(text, options, font, text_color):
    """Draw right-to-left text with khatt, laid out like draw_text_on_image."""
    pad = 2
    ascent, descent = font.getmetrics()
    left, top, right, bottom = khatt.text_bbox(text, anchor="ls", **options)
    ascent, descent = max(ascent, -top), max(descent, bottom)
    width = max(1, right - left + pad * 2)
    height = max(1, pad + ascent + descent + pad)
    text_image = Image.new("RGBA", (width, height), (255, 255, 255, 0))
    khatt.draw_text(
        text_image, (pad, pad + ascent), text, anchor="ls", fill=text_color, **options
    )
    return text_image


def draw_text_on_image(text, font, text_color, font_path=None):
    """
    Draw text into a transparent RGBA image using Pillow.

    - Uses dual-font rendering: English (ASCII) segments use the 'en' mapped font,
      other characters use the target language font to avoid tofu.
    - Aligns runs to a common baseline to prevent clipping.

    Args:
        text (str): The text to render.
        font (PIL.ImageFont.ImageFont): Base font object (size is read and applied).
        text_color (tuple): Text color as (R, G, B).
        font_path (str, optional): Unused in Pillow path; kept for compatibility.

    Returns:
        PIL.Image.Image: An RGBA image containing the rendered text.
    """

    options = _shaping_options(text, font)
    if options:
        return _draw_shaped_text(text, options, font, text_color)

    font_size = getattr(font, "size", 40)

    # Prepare Latin font for ASCII
    try:
        en_font_path = FontConfig().get_font_path("en")
        latin_font = ImageFont.truetype(en_font_path, int(font_size))
    except Exception:
        latin_font = font

    def is_ascii_latin(ch: str) -> bool:
        cp = ord(ch)
        return 0x20 <= cp <= 0x7E

    # Segment text into ASCII vs non-ASCII runs
    runs = []
    if text:
        current = [text[0]]
        current_is_ascii = is_ascii_latin(text[0])
        for ch in text[1:]:
            if is_ascii_latin(ch) == current_is_ascii:
                current.append(ch)
            else:
                runs.append(
                    ("".join(current), latin_font if current_is_ascii else font)
                )
                current = [ch]
                current_is_ascii = not current_is_ascii
        runs.append(("".join(current), latin_font if current_is_ascii else font))
    else:
        runs = [("", font)]

    # Measure runs
    widths = []
    ascents = []
    descents = []
    for seg, fnt in runs:
        if hasattr(fnt, "getbbox"):
            bbox = fnt.getbbox(seg or " ")
            w = max(1, bbox[2] - bbox[0])
        else:
            w = max(1, int(font_size))
        widths.append(w)
        if hasattr(fnt, "getmetrics"):
            try:
                metrics = fnt.getmetrics()
                if isinstance(metrics, (tuple, list)) and len(metrics) == 2:
                    a, d = metrics
                else:
                    raise ValueError("Invalid font metrics")
            except Exception:
                a, d = int(font_size * 0.8), int(font_size * 0.2)
        else:
            a, d = int(font_size * 0.8), int(font_size * 0.2)
        ascents.append(max(1, int(a)))
        descents.append(max(0, int(d)))

    pad = 2
    max_ascent = max(ascents) if ascents else int(font_size)
    max_descent = max(descents) if descents else int(font_size * 0.3)
    baseline_y = pad + max_ascent
    total_w = max(1, sum(widths) + pad * 2)
    total_h = max(1, pad + max_ascent + max_descent + pad)

    text_image = Image.new("RGBA", (total_w, total_h), (255, 255, 255, 0))
    draw = ImageDraw.Draw(text_image)
    x = pad
    for idx, (seg, fnt) in enumerate(runs):
        if seg:
            y = baseline_y - ascents[idx]
            draw.text((x, y), seg, font=fnt, fill=text_color)
        x += widths[idx]
    return text_image


def create_filled_polygon_mask(bounding_box, image_size, fill_color):
    """
    Create a filled polygon mask for the bounding box area.

    Args:
        bounding_box (list): The bounding box coordinates.
        image_size (tuple): The size of the image (width, height).
        fill_color (tuple): The fill color (R, G, B, A).

    Returns:
        PIL.Image.Image: The mask image.
    """
    mask_image = Image.new("RGBA", image_size, (255, 255, 255, 0))
    mask_draw = ImageDraw.Draw(mask_image)
    pts = [
        (bounding_box[i], bounding_box[i + 1]) for i in range(0, len(bounding_box), 2)
    ]
    mask_draw.polygon(pts, fill=fill_color)
    return mask_image


# Function to Plot Bounding Boxes on Image. Set display=True to display the image in a notebook.
# Saves images to ./analyzed_images
def plot_bounding_boxes(
    image_path, line_bounding_boxes, language_code="en", display=True
):
    # Create output directory if it doesn't exist
    os.makedirs("./analyzed_images", exist_ok=True)

    image = Image.open(image_path)
    draw = ImageDraw.Draw(image)

    font_size = 20
    # Load the font using FontConfig
    font_config = FontConfig()
    font_path = font_config.get_font_path(language_code)
    font = ImageFont.truetype(font_path, font_size)

    for line_info in line_bounding_boxes:
        print(line_info)
        bounding_box = line_info["bounding_box"]
        confidence = line_info["confidence"]
        pts = [
            (bounding_box[i], bounding_box[i + 1])
            for i in range(0, len(bounding_box), 2)
        ]

        # Draw thicker polygon for bounding box with width parameter
        draw.line(pts + [pts[0]], fill="yellow", width=4)

        # Coordinates for the text
        x, y = bounding_box[0], bounding_box[1] - font_size

        # Draw white text outline
        outline_range = 2
        for dx in range(-outline_range, outline_range + 1):
            for dy in range(-outline_range, outline_range + 1):
                if dx != 0 or dy != 0:
                    draw.text(
                        (x + dx, y + dy),
                        f"{line_info['text']} ({confidence:.2f})",
                        font=font,
                        fill="white",
                    )

        # Draw black text
        draw.text(
            (x, y), f"{line_info['text']} ({confidence:.2f})", font=font, fill="black"
        )

    # Save the annotated image with optimization
    output_path = os.path.join("./analyzed_images", os.path.basename(image_path))
    save_optimized_image(image, output_path)

    if display:
        with Image.open(image_path) as original_image:
            _show_image_comparison(
                image,
                original_image,
                "Image with Bounding Boxes",
                "Original Image",
            )


def display_image(image_path, annotated_image_path):
    """
    Display the original image and the annotated image side by side.

    Args:
        image_path (str): Path to the original image file.
        annotated_image (PIL.Image.Image): The image annotated with translated text.
    """
    with (
        Image.open(annotated_image_path) as annotated_image,
        Image.open(image_path) as original_image,
    ):
        _show_image_comparison(
            annotated_image,
            original_image,
            "Annotated Image with Translated Text",
            "Original Image",
        )


def retrieve_bounding_boxes_by_image_path(image_path):
    image_name = os.path.basename(image_path).split(".")[0]
    json_path = f"./bounding_boxes/{image_name}.json"
    if os.path.exists(json_path):
        bounding_boxes = load_bounding_boxes(json_path)
        if os.path.exists(image_path):
            return bounding_boxes
        else:
            print(f"Image file {image_path} does not exist.")
    else:
        print(f"Bounding box data {json_path} does not exist.")


def get_image_mode(image_path):
    """
    Determine the appropriate image mode (RGBA or RGB) based on the file extension.

    Args:
        image_path (str or Path): The path to the image file.

    Returns:
        str: 'RGBA' for PNG/WebP files, 'RGB' for JPG/JPEG files.
    """
    extension = get_filename_and_extension(image_path)[1]
    if extension in RGBA_IMAGE_EXTENSIONS or extension == WEBP_EXTENSION:
        return "RGBA"
    elif extension in RGB_IMAGE_EXTENSIONS:
        return "RGB"
    else:
        raise ValueError(f"Unsupported image format: {extension}")
