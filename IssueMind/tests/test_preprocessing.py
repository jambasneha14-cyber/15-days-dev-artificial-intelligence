import pytest
from src.preprocessing import clean
from src.data_loader import load


def test_case():
    assert clean(" HéLLo,   A! ") == "héllo a"


def test_missing():
    assert clean(None, float("nan"), "yes") == "yes"


def test_schema(tmp_path):
    for file in ["issues", "duplicate_pairs"]:
        (tmp_path / (file + ".csv")).write_text("x\n1")
    with pytest.raises(ValueError):
        load(tmp_path)
