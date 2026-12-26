import pytest

from cheburek_core import Chain, errors

GUILD_ID = "1"


@pytest.fixture
def chain():
    return Chain()


def test_chain_creation(chain: Chain):
    chain.get_chain(GUILD_ID)
    assert GUILD_ID in chain.chains


def test_empty_chain(chain: Chain):
    with pytest.raises(errors.NotEnoughWordsError):
        chain.generate_message(GUILD_ID)


def test_word_processing(chain: Chain):
    chain.process_words(GUILD_ID, ["hello", "world"])
    assert chain.get_words_count(GUILD_ID) == 2
    assert chain.get_links_count(GUILD_ID) == 3


def test_generation(chain: Chain):
    words = ["hello", "beautiful", "testing", "world"]
    chain.process_words(GUILD_ID, words)
    message = chain.generate_message(GUILD_ID).split(" ")
    assert len(message) > 0
    assert all(item in words for item in message)
