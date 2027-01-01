import pytest
from io import BytesIO
from src.preprocessing import Image, normalize, resize, read, np


def test_resize():
    assert resize(Image.new("RGB", (5, 10))).shape == (32, 32, 3)


def test_scale():
    assert normalize(np.full((32, 32, 3), 255, dtype="uint8")).min() == 1


def test_gray():
    buf = BytesIO()
    Image.new("L", (10, 10)).save(buf, format="PNG")
    assert read(buf).mode == "RGB"


def test_invalid():
    with pytest.raises(OSError):
        read(BytesIO(b"broken"))


def test_shape():
    with pytest.raises(ValueError):
        normalize(np.zeros((4, 4)))
