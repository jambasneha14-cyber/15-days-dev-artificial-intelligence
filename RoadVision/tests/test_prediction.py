import numpy as np
from src.data_loader import LABELS, encode
from src.cnn_model import build
from src.prediction import scores


def test_mapping():
    assert LABELS["14"] == "Stop"


def test_output():
    result = scores(build(), np.zeros((32, 32, 3), dtype="uint8"))
    assert result.shape == (12,) and np.isclose(sum(result), 1)


def test_encoding():
    assert [encode(k) for k in LABELS] == list(range(12))
