"""Compute macro scores on the official test portion."""

from sklearn.metrics import (
    accuracy_score,
    precision_recall_fscore_support,
    confusion_matrix,
)
from .preprocessing import normalize
import numpy as np


def evaluate(model, x, y, s):
    test = normalize(x[s == 2])
    truth = y[s == 2]
    pred = np.concatenate(
        [
            model(test[i : i + 128], training=False).numpy()
            for i in range(0, len(test), 128)
        ]
    ).argmax(1)
    return dict(
        zip(
            ["Accuracy", "Precision", "Recall", "Macro F1"],
            [
                accuracy_score(truth, pred),
                *precision_recall_fscore_support(
                    truth, pred, average="macro", zero_division=0
                )[:3],
            ],
        )
    ), confusion_matrix(truth, pred)
