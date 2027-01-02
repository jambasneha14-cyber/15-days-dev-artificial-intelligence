"""Infer scores from a local training run."""

from .data_loader import MODEL
from .preprocessing import normalize


def restore():
    from tensorflow.keras.models import load_model

    return load_model(MODEL, compile=False, safe_mode=True)


def scores(model, x):
    return model(normalize(x[None]), training=False).numpy()[0]
