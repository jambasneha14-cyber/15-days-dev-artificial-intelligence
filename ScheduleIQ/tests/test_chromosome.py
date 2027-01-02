from src.genetic_algorithm import evolve
from src.data_loader import College


def test_sessions():
    c = College()
    plan, errors, h, _ = evolve(c, 6, 4)
    assert (
        plan.keys() == c.events.keys() and h.best.is_monotonic_increasing and not errors
    )
