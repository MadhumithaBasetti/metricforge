from __future__ import annotations

import random
from collections.abc import Iterable
from typing import TypeVar

T = TypeVar("T")


def deterministic_sample(items: Iterable[T], sample_size: int, seed: int) -> list[T]:
    if sample_size < 1:
        raise ValueError("sample_size must be at least 1")
    values = list(items)
    if sample_size > len(values):
        raise ValueError(f"requested {sample_size} samples from only {len(values)} items")
    return random.Random(seed).sample(values, sample_size)


def reservoir_sample(items: Iterable[T], sample_size: int, seed: int) -> list[T]:
    if sample_size < 1:
        raise ValueError("sample_size must be at least 1")
    rng = random.Random(seed)
    reservoir: list[T] = []
    count = 0
    for count, item in enumerate(items, 1):
        if count <= sample_size:
            reservoir.append(item)
        else:
            replacement = rng.randrange(count)
            if replacement < sample_size:
                reservoir[replacement] = item
    if count < sample_size:
        raise ValueError(f"requested {sample_size} samples from only {count} eligible items")
    rng.shuffle(reservoir)
    return reservoir