"""Bound soft cost below one hard violation."""


def fitness(errors, cost):
    return -len(errors) - cost / (cost + 500)
