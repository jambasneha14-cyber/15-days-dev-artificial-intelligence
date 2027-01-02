"""Resample individual placements without changing the required roster."""


def mutate(c, plan, rate, rng):
    return {
        k: rng.choice(c.options[k]) if rng.random() < rate else g
        for k, g in plan.items()
    }
