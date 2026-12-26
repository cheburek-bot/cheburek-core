import random
import textwrap

from PIL import Image, ImageDraw, ImageFont

from .errors import NotEnoughImagesError

FONT_TIMES = "assets/fonts/timesnewromanpsmt.ttf"
FONT_IMPACT = "assets/fonts/impact.ttf"

TEMPLATE_FRESCO = "assets/images/fresco.jpg"
TEMPLATE_DEMOTIVATOR = "assets/images/demotivator.jpg"


class MemeGenerator:
    def __init__(self, max_images_size_per_guild: float = 10 * 1024**2) -> None:
        self.images: dict[str, list[Image.Image]] = {}
        self.max_images_size_per_guild = max_images_size_per_guild

    def get_images(self, guild_id: str) -> list[Image.Image]:
        if guild_id not in self.images:
            self.images[guild_id] = []

        return self.images[guild_id]

    def get_images_size(self, guild_id: str) -> int:
        return sum(len(img.tobytes()) for img in self.get_images(guild_id))

    def save_image(self, guild_id: str, image: Image.Image) -> None:
        guild = self.get_images(guild_id)

        max_size = self.max_images_size_per_guild
        image_size = len(image.tobytes())

        if image_size > max_size:
            return

        guild_size = self.get_images_size(guild_id)

        # Remove oldest images until the new image fits.
        while guild and guild_size + image_size > max_size:
            oldest = guild.pop(0)
            guild_size -= len(oldest.tobytes())

        guild.append(image)

    def get_random_image(self, guild_id: str) -> Image.Image:
        guild = self.get_images(guild_id)

        if not guild:
            raise NotEnoughImagesError("The image list is empty")

        return random.choice(guild)

    def get_images_count(self, guild_id: str) -> int:
        return len(self.get_images(guild_id))

    def create_fresco(self, message: str) -> Image.Image:
        font = ImageFont.truetype(FONT_TIMES, 20)
        tmpl = Image.open(TEMPLATE_FRESCO)

        draw = ImageDraw.Draw(tmpl)

        lines = textwrap.wrap(message, width=30)
        text = "\n".join(lines)

        draw.multiline_text(
            (165, 150),
            text,
            fill="black",
            font=font,
            spacing=4,
            anchor="md",
            align="center",
        )

        return tmpl

    def create_demotivator(self, message: str, img: Image.Image) -> Image.Image:
        font = ImageFont.truetype(FONT_TIMES, 120)

        img = img.resize((1576, 1479))

        tmpl = Image.open(TEMPLATE_DEMOTIVATOR)
        tmpl.paste(img, (134, 142))

        draw = ImageDraw.Draw(tmpl)

        lines = textwrap.wrap(message, width=30)
        text = "\n".join(lines)

        draw.multiline_text(
            (925, 1800),
            text,
            fill="white",
            font=font,
            spacing=4,
            anchor="ms",
            align="center",
        )

        return tmpl

    def create_meme(
        self, message1: str, message2: str, img: Image.Image
    ) -> Image.Image:
        font = ImageFont.truetype(FONT_IMPACT, 36)

        img = img.resize((640, 480), Image.Resampling.LANCZOS)
        draw = ImageDraw.Draw(img)

        lines1 = textwrap.wrap(message1, width=30)
        lines2 = textwrap.wrap(message2, width=30)

        text1 = "\n".join(lines1)
        text2 = "\n".join(lines2)

        draw.multiline_text(
            (img.width / 2, 50),
            text1,
            fill="white",
            font=font,
            spacing=4,
            anchor="ms",
            align="center",
            stroke_width=5,
            stroke_fill="black",
        )

        draw.multiline_text(
            (img.width / 2, img.height - 20),
            text2,
            fill="white",
            font=font,
            spacing=4,
            anchor="md",
            align="center",
            stroke_width=5,
            stroke_fill="black",
        )

        return img
