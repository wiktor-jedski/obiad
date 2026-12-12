"""Bind an operation to a recipe instruction and its review frames."""

from collections.abc import Callable
from dataclasses import dataclass


@dataclass(frozen=True)
class Step:
    action: Callable[[str], None]
    probes: tuple[tuple[int, str], ...]
    half_frames: bool = False
    high_view: bool = False
