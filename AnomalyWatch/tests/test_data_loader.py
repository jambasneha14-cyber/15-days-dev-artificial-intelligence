import pytest
from src.data_loader import load, FLAGS
from src.preprocessing import sensors, split


def test_schema(tmp_path):
    f = tmp_path / "bad.csv"
    f.write_text("x\n1")
    with pytest.raises(ValueError):
        load(f)


def test_numeric():
    assert sensors(load()).select_dtypes("number").shape[1] == 5


def test_labels():
    assert not set(FLAGS) & set(sensors(load()))


def test_holdout():
    a, b = split(load())
    assert a.index.max() < b.index.min()
