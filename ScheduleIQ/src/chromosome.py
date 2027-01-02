"""An ordered map binds each session identity to one placement."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Session:
    faculty: str
    division: str
    subject: str
    kind: str
    duration: int
    size: int


@dataclass(frozen=True)
class Gene:
    slot: int
    room: str


def occupied(session, gene):
    return range(gene.slot, gene.slot + session.duration)
