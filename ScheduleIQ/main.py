"""Run the default optimization and inspect convergence."""

from src.data_loader import College
from src.genetic_algorithm import evolve

if __name__ == "__main__":
    print(evolve(College())[1:])
