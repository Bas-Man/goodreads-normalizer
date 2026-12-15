import pytest

from goodreads_normalizer.models import BindingFormat

TEST_DATA_AUDIO = [
    (
        "audiobook",
        BindingFormat.from_str("audiobook"),
    ),
    (
        "mp3 cd",
        BindingFormat.from_str("audiobook"),
    ),
    (
        "Audible Audio",
        BindingFormat.from_str("audiobook"),
    ),
    (
        "Audio CD",
        BindingFormat.from_str("audiobook"),
    ),
]


@pytest.mark.parametrize("binding, binding_format", TEST_DATA_AUDIO)
def test_binding_audio(binding: str, binding_format: BindingFormat):
    assert binding_format == BindingFormat.from_str(binding)
    assert binding_format.is_audiobook


TEST_DATA_KINDLE = [("Kindle")]


@pytest.mark.parametrize("binding", TEST_DATA_KINDLE)
def test_binding_kindle(binding: str):
    assert BindingFormat.from_str(binding).is_kindle


TEST_DATA_PAPERBACK = [
    ("Paperback"),
    ("Mass Market Paperback"),
]


@pytest.mark.parametrize("binding", TEST_DATA_PAPERBACK)
def test_binding_paperback(binding: str):
    assert BindingFormat.from_str(binding).is_paperback


TEST_DATA_HARDCOVER = [("Hardcover")]


@pytest.mark.parametrize("binding", TEST_DATA_HARDCOVER)
def test_binding_hardcover(binding: str):
    assert BindingFormat.from_str(binding).is_hardcover
