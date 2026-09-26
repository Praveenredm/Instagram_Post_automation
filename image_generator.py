from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
import requests
from io import BytesIO

from config import IMAGE_WIDTH, IMAGE_HEIGHT, INSTAGRAM_USERNAME


# ============================================================
# FONT LOADER
# ============================================================

def load_font(size, bold=False):

    if bold:
        fonts = [
            "C:/Windows/Fonts/arialbd.ttf",
            "C:/Windows/Fonts/segoeuib.ttf",
            "C:/Windows/Fonts/verdana-bold.ttf",
        ]
    else:
        fonts = [
            "C:/Windows/Fonts/arial.ttf",
            "C:/Windows/Fonts/segoeui.ttf",
            "C:/Windows/Fonts/verdana.ttf",
        ]

    for path in fonts:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)

    return ImageFont.load_default()


# ============================================================
# DOWNLOAD NEWS IMAGE
# ============================================================

def download_image(image_url):

    if not image_url:
        return None

    try:

        response = requests.get(
            image_url,
            timeout=15,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        response.raise_for_status()

        image = Image.open(
            BytesIO(response.content)
        ).convert("RGB")

        return image

    except Exception as error:

        print(
            f"Image download failed: {error}"
        )

        return None


# ============================================================
# CREATE GRADIENT
# ============================================================

def create_gradient(
    width,
    height,
    color1,
    color2
):

    image = Image.new(
        "RGB",
        (width, height)
    )

    pixels = image.load()

    for y in range(height):

        ratio = y / height

        r = int(
            color1[0] * (1 - ratio)
            + color2[0] * ratio
        )

        g = int(
            color1[1] * (1 - ratio)
            + color2[1] * ratio
        )

        b = int(
            color1[2] * (1 - ratio)
            + color2[2] * ratio
        )

        for x in range(width):
            pixels[x, y] = (r, g, b)

    return image


# ============================================================
# CROP IMAGE TO FIT
# ============================================================

def crop_to_ratio(
    image,
    target_width,
    target_height
):

    image_ratio = image.width / image.height
    target_ratio = target_width / target_height

    if image_ratio > target_ratio:

        new_height = image.height

        new_width = int(
            new_height * target_ratio
        )

    else:

        new_width = image.width

        new_height = int(
            new_width / target_ratio
        )

    left = (
        image.width - new_width
    ) // 2

    top = (
        image.height - new_height
    ) // 2

    image = image.crop(
        (
            left,
            top,
            left + new_width,
            top + new_height
        )
    )

    return image.resize(
        (target_width, target_height),
        Image.Resampling.LANCZOS
    )


# ============================================================
# ROUNDED IMAGE
# ============================================================

def rounded_image(
    image,
    radius=30
):

    mask = Image.new(
        "L",
        image.size,
        0
    )

    mask_draw = ImageDraw.Draw(mask)

    mask_draw.rounded_rectangle(
        (
            0,
            0,
            image.width,
            image.height
        ),
        radius=radius,
        fill=255
    )

    result = Image.new(
        "RGBA",
        image.size,
        (0, 0, 0, 0)
    )

    result.paste(
        image,
        (0, 0),
        mask
    )

    return result


# ============================================================
# TEXT WRAPPING
# ============================================================

def wrap_text(
    draw,
    text,
    font,
    max_width
):

    words = text.split()

    lines = []

    current = ""

    for word in words:

        test = (
            current + " " + word
        ).strip()

        bbox = draw.textbbox(
            (0, 0),
            test,
            font=font
        )

        width = (
            bbox[2] - bbox[0]
        )

        if width <= max_width:

            current = test

        else:

            if current:
                lines.append(current)

            current = word

    if current:
        lines.append(current)

    return lines


# ============================================================
# DRAW MULTILINE TEXT
# ============================================================

def draw_wrapped_text(
    draw,
    text,
    x,
    y,
    font,
    max_width,
    fill,
    spacing=8,
    max_lines=4
):

    lines = wrap_text(
        draw,
        text,
        font,
        max_width
    )

    lines = lines[:max_lines]

    current_y = y

    for line in lines:

        draw.text(
            (x, current_y),
            line,
            font=font,
            fill=fill
        )

        bbox = draw.textbbox(
            (x, current_y),
            line,
            font=font
        )

        height = (
            bbox[3] - bbox[1]
        )

        current_y += (
            height + spacing
        )

    return current_y


# ============================================================
# CATEGORY SETTINGS
# ============================================================

CATEGORY_SETTINGS = {

    "technology": {
        "label": "TECHNOLOGY",
        "primary": (20, 80, 180),
        "secondary": (5, 15, 45)
    },

    "ai": {
        "label": "ARTIFICIAL INTELLIGENCE",
        "primary": (120, 50, 200),
        "secondary": (25, 5, 55)
    },

    "cybersecurity": {
        "label": "CYBERSECURITY",
        "primary": (10, 120, 180),
        "secondary": (5, 10, 30)
    },

    "business": {
        "label": "BUSINESS",
        "primary": (30, 120, 80),
        "secondary": (5, 25, 20)
    },

    "finance": {
        "label": "FINANCE",
        "primary": (180, 130, 20),
        "secondary": (30, 20, 5)
    },

    "sports": {
        "label": "SPORTS",
        "primary": (220, 70, 20),
        "secondary": (55, 10, 5)
    },

    "science": {
        "label": "SCIENCE",
        "primary": (30, 130, 180),
        "secondary": (5, 20, 35)
    },

    "health": {
        "label": "HEALTH",
        "primary": (20, 150, 110),
        "secondary": (5, 30, 25)
    },

    "entertainment": {
        "label": "ENTERTAINMENT",
        "primary": (190, 40, 100),
        "secondary": (45, 5, 25)
    },

    "gaming": {
        "label": "GAMING",
        "primary": (100, 60, 220),
        "secondary": (20, 5, 45)
    },

    "automotive": {
        "label": "AUTOMOTIVE",
        "primary": (180, 50, 40),
        "secondary": (30, 8, 5)
    },

    "world": {
        "label": "WORLD",
        "primary": (40, 100, 170),
        "secondary": (5, 15, 40)
    },

    "india": {
        "label": "INDIA",
        "primary": (220, 100, 20),
        "secondary": (50, 15, 5)
    },

    "general": {
        "label": "NEWS",
        "primary": (50, 70, 160),
        "secondary": (10, 10, 35)
    }
}


# ============================================================
# MAIN IMAGE GENERATOR
# ============================================================

def create_post_image(
    headline,
    summary,
    category,
    source,
    image_url,
    output_path
):

    width = IMAGE_WIDTH
    height = IMAGE_HEIGHT

    settings = CATEGORY_SETTINGS.get(
        category,
        CATEGORY_SETTINGS["general"]
    )

    primary = settings["primary"]
    secondary = settings["secondary"]

    # --------------------------------------------------------
    # BACKGROUND
    # --------------------------------------------------------

    background = create_gradient(
        width,
        height,
        primary,
        secondary
    ).convert("RGBA")

    draw = ImageDraw.Draw(
        background,
        "RGBA"
    )

    # --------------------------------------------------------
    # DARK OVERLAY
    # --------------------------------------------------------

    overlay = Image.new(
        "RGBA",
        (width, height),
        (0, 0, 0, 60)
    )

    background.alpha_composite(
        overlay
    )

    # --------------------------------------------------------
    # NEWS IMAGE
    # --------------------------------------------------------

    news_image = download_image(
        image_url
    )

    image_x = 60
    image_y = 55
    image_width = 960
    image_height = 600

    if news_image:

        news_image = crop_to_ratio(
            news_image,
            image_width,
            image_height
        )

        news_image = rounded_image(
            news_image,
            35
        )

        background.alpha_composite(
            news_image,
            (
                image_x,
                image_y
            )
        )

        # Dark gradient over bottom of image

        gradient = Image.new(
            "RGBA",
            (
                image_width,
                image_height
            ),
            (0, 0, 0, 0)
        )

        gradient_draw = ImageDraw.Draw(
            gradient
        )

        for y in range(
            image_height // 2,
            image_height
        ):

            alpha = int(
                180 *
                (
                    y -
                    image_height // 2
                )
                /
                (
                    image_height // 2
                )
            )

            gradient_draw.line(
                (
                    0,
                    y,
                    image_width,
                    y
                ),
                fill=(0, 0, 0, alpha)
            )

        background.alpha_composite(
            gradient,
            (
                image_x,
                image_y
            )
        )

    else:

        # Fallback if article has no image

        draw.rounded_rectangle(
            (
                image_x,
                image_y,
                image_x + image_width,
                image_y + image_height
            ),
            radius=35,
            fill=(
                primary[0],
                primary[1],
                primary[2],
                180
            )
        )

        fallback_font = load_font(
            55,
            bold=True
        )

        draw.text(
            (
                image_x + 300,
                image_y + 250
            ),
            "NEWS",
            font=fallback_font,
            fill="white"
        )

    # --------------------------------------------------------
    # CATEGORY BADGE
    # --------------------------------------------------------

    badge_font = load_font(
        28,
        bold=True
    )

    badge_text = settings["label"]

    bbox = draw.textbbox(
        (0, 0),
        badge_text,
        font=badge_font
    )

    badge_width = (
        bbox[2] - bbox[0] + 45
    )

    draw.rounded_rectangle(
        (
            80,
            80,
            80 + badge_width,
            135
        ),
        radius=25,
        fill=(
            primary[0],
            primary[1],
            primary[2],
            235
        )
    )

    draw.text(
        (
            102,
            91
        ),
        badge_text,
        font=badge_font,
        fill="white"
    )

    # --------------------------------------------------------
    # BREAKING LABEL
    # --------------------------------------------------------

    breaking_font = load_font(
        25,
        bold=True
    )

    breaking_text = "NEWS UPDATE"

    draw.rounded_rectangle(
        (
            760,
            80,
            1000,
            135
        ),
        radius=25,
        fill=(190, 30, 45, 235)
    )

    draw.text(
        (
            790,
            94
        ),
        breaking_text,
        font=breaking_font,
        fill="white"
    )

    # --------------------------------------------------------
    # WHITE CONTENT CARD
    # --------------------------------------------------------

    card_x = 45
    card_y = 690
    card_width = 990
    card_height = 585

    # Shadow

    shadow = Image.new(
        "RGBA",
        (width, height),
        (0, 0, 0, 0)
    )

    shadow_draw = ImageDraw.Draw(
        shadow
    )

    shadow_draw.rounded_rectangle(
        (
            card_x + 8,
            card_y + 10,
            card_x + card_width + 8,
            card_y + card_height + 10
        ),
        radius=35,
        fill=(0, 0, 0, 100)
    )

    shadow = shadow.filter(
        ImageFilter.GaussianBlur(12)
    )

    background.alpha_composite(
        shadow
    )

    # White card

    draw.rounded_rectangle(
        (
            card_x,
            card_y,
            card_x + card_width,
            card_y + card_height
        ),
        radius=35,
        fill=(250, 250, 250, 255)
    )

    # --------------------------------------------------------
    # HEADLINE
    # --------------------------------------------------------

    headline_font = load_font(
        55,
        bold=True
    )

    headline_y = 730

    headline_end = draw_wrapped_text(
        draw,
        headline.upper(),
        85,
        headline_y,
        headline_font,
        900,
        (125, 25, 35, 255),
        spacing=8,
        max_lines=3
    )

    # --------------------------------------------------------
    # DIVIDER
    # --------------------------------------------------------

    divider_y = headline_end + 20

    draw.line(
        (
            85,
            divider_y,
            995,
            divider_y
        ),
        fill=(
            primary[0],
            primary[1],
            primary[2],
            255
        ),
        width=4
    )

    # --------------------------------------------------------
    # SUMMARY
    # --------------------------------------------------------

    summary_font = load_font(
        25
    )

    summary_y = divider_y + 25

    draw_wrapped_text(
        draw,
        summary,
        85,
        summary_y,
        summary_font,
        900,
        (55, 55, 55, 255),
        spacing=7,
        max_lines=5
    )

    # --------------------------------------------------------
    # FOOTER
    # --------------------------------------------------------

    footer_y = 1190

    draw.line(
        (
            85,
            footer_y,
            995,
            footer_y
        ),
        fill=(210, 210, 210, 255),
        width=2
    )

    source_font = load_font(
        22,
        bold=True
    )

    small_font = load_font(
        20
    )

    draw.text(
        (
            85,
            1210
        ),
        "SOURCE",
        font=source_font,
        fill=(
            primary[0],
            primary[1],
            primary[2],
            255
        )
    )

    source_name = source[:42]

    draw.text(
        (
            190,
            1212
        ),
        source_name,
        font=small_font,
        fill=(60, 60, 60, 255)
    )

    draw.text(
        (
            85,
            1245
        ),
        INSTAGRAM_USERNAME,
        font=load_font(
            22,
            bold=True
        ),
        fill=(
            120,
            25,
            35,
            255
        )
    )

    # --------------------------------------------------------
    # SAVE
    # --------------------------------------------------------

    output_directory = os.path.dirname(
        output_path
    )

    if output_directory:

        os.makedirs(
            output_directory,
            exist_ok=True
        )

    background.convert(
        "RGB"
    ).save(
        output_path,
        "JPEG",
        quality=95
    )

    return output_path