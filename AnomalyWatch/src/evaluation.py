"""Compare outliers with a separate failure proxy."""

from sklearn.metrics import (
    precision_recall_fscore_support,
    confusion_matrix,
    average_precision_score,
)


def evaluate(out):
    y = out["Machine failure"]
    p, r, f, _ = precision_recall_fscore_support(
        y, out.flag, average="binary", zero_division=0
    )
    return {
        "Precision": p,
        "Recall": r,
        "F1": f,
        "Average precision": average_precision_score(y, out.score),
    }, confusion_matrix(y, out.flag, labels=[0, 1])
