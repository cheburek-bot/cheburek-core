import re

from PIL import Image

from .chain import Chain
from .meme_generator import MemeGenerator


class Cheburek:
    def __init__(
        self,
        max_images_size_per_guild: float = 10 * 1024**2,
    ) -> None:
        self.chain = Chain()
        self.meme_generator = MemeGenerator(max_images_size_per_guild)

    def process_message(self, guild_id: str, message: str) -> None:
        clean_content = re.sub(
            r"https?:\/\/[^\s)\]]+",
            "",
            message,
        )
        clean_content = re.sub(r"<@(!|&)?\d+>", "", clean_content)
        clean_content = re.sub(r"\s+", " ", clean_content).strip()

        words = clean_content.split(" ")

        self.chain.process_words(guild_id, words)

    def generate_message(
        self, guild_id: str, min_length: int = 2, max_length: int = 10
    ) -> str:
        return self.chain.generate_message(guild_id, min_length, max_length)

    def save_image(self, guild_id: str, image: Image.Image) -> None:
        self.meme_generator.save_image(guild_id, image)

    def get_random_image(self, guild_id: str) -> Image.Image:
        return self.meme_generator.get_random_image(guild_id)

    def create_meme(self, guild_id: str) -> Image.Image:
        message1 = self.generate_message(guild_id, 2, 8)
        message2 = self.generate_message(guild_id, 2, 8)
        img = self.get_random_image(guild_id)

        return self.meme_generator.create_meme(message1, message2, img)

    def create_fresco(self, guild_id: str) -> Image.Image:
        message = self.generate_message(guild_id, 2, 10)
        return self.meme_generator.create_fresco(message)

    def create_demotivator(self, guild_id: str) -> Image.Image:
        message = self.generate_message(guild_id, 2, 8)
        img = self.get_random_image(guild_id)

        return self.meme_generator.create_demotivator(message, img)

    def get_words_count(self, guild_id: str) -> int:
        return self.chain.get_words_count(guild_id)

    def get_images_count(self, guild_id: str) -> int:
        return self.meme_generator.get_images_count(guild_id)
