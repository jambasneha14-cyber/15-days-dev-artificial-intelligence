"""Print test metrics after training."""

from src.data_loader import load
from src.prediction import restore
from src.evaluation import evaluate

if __name__ == "__main__":
    print(evaluate(restore(), *load()))
