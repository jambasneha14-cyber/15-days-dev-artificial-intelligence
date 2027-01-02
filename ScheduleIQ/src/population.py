"""Place free sessions first where possible and repair conflicts after variation."""

from .constraints import resources


def place(c, rng, proposal=None):
    keys = list(c.events)
    rng.shuffle(keys)
    used = set()
    result = {}
    for k in keys:
        e = c.events[k]
        options = c.options[k]
        g = proposal[k] if proposal else rng.choice(options)
        if not used.isdisjoint(resources(e, g)):
            for candidate in rng.sample(options, len(options)):
                if used.isdisjoint(resources(e, candidate)):
                    g = candidate
                    break
        result[k] = g
        used.update(resources(e, g))
    return {k: result[k] for k in c.events}
