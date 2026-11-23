from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    id: str
    packages: int
    urgent: bool
    days_waiting: int


@dataclass(frozen=True)
class Decision:
    accepted: tuple[str, ...]
    deferred: tuple[str, ...]

