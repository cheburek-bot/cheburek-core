import pytest
from PIL import Image

from cheburek_core import MemeGenerator, errors


@pytest.fixture
def generator():
    return MemeGenerator()


@pytest.fixture
def sample_image():
    return Image.new("RGB", (800, 600), "red")


# Guild management


def test_get_guild_creates_new_guild(generator: MemeGenerator):
    guild = generator.get_images("123")

    assert guild == []
    assert generator.images["123"] is guild


def test_get_guild_returns_existing_guild(generator: MemeGenerator):
    first = generator.get_images("123")
    second = generator.get_images("123")

    assert first is second


def test_save_image(generator: MemeGenerator, sample_image: Image.Image):
    generator.save_image("123", sample_image)

    assert generator.get_images_count("123") == 1
    assert generator.get_images("123")[0] is sample_image


def test_get_images_count(generator: MemeGenerator):
    generator.save_image("123", Image.new("RGB", (10, 10)))
    generator.save_image("123", Image.new("RGB", (10, 10)))

    assert generator.get_images_count("123") == 2
    assert generator.get_images_count("456") == 0


def test_get_random_image(generator: MemeGenerator):
    images = [
        Image.new("RGB", (10, 10), "red"),
        Image.new("RGB", (10, 10), "blue"),
    ]

    for image in images:
        generator.save_image("123", image)

    result = generator.get_random_image("123")

    assert result in images


def test_get_random_image_empty_guild(generator: MemeGenerator):
    with pytest.raises(errors.NotEnoughImagesError):
        generator.get_random_image("123")


# Image generation


def test_create_meme(generator: MemeGenerator, sample_image: Image.Image):
    result = generator.create_meme("Top text", "Bottom text", sample_image)

    assert isinstance(result, Image.Image)
    assert result.size == (640, 480)


def test_create_fresco(generator: MemeGenerator):
    result = generator.create_fresco("Test message")

    assert isinstance(result, Image.Image)


def test_create_demotivator(generator: MemeGenerator, sample_image: Image.Image):
    result = generator.create_demotivator("Test message", sample_image)

    assert isinstance(result, Image.Image)
    assert result.size == (1843, 2048)


def test_save_image_overflow():
    generator = MemeGenerator(max_images_size_per_guild=500)

    first = Image.new("RGB", (10, 10), "red")  # 300 bytes
    second = Image.new("RGB", (10, 10), "blue")  # 300 bytes

    generator.save_image("123", first)
    generator.save_image("123", second)

    images = generator.get_images("123")

    assert len(images) == 1
    assert images[0] is second


def test_save_image_exceeds_max_size():
    generator = MemeGenerator(max_images_size_per_guild=100)

    image = Image.new("RGB", (10, 10), "red")

    generator.save_image("123", image)

    assert generator.get_images_count("123") == 0
