"""sieve.py — الگوریتم غربال اراتستن (مرحله‌محور)"""

import math
from typing import Dict, List


def is_prime_simple(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def primes_up_to(n: int) -> List[int]:
    return [p for p in range(2, n + 1) if is_prime_simple(p)]


class SieveResult:
    def __init__(self, start: int, end: int):
        self.start = start
        self.end = end
        self.numbers: List[int] = list(range(start, end + 1))
        self.status: Dict[int, str] = {n: "prime" for n in self.numbers}
        self.deleted_order: List[int] = []
        self.deleted_by: Dict[int, int] = {}
        self.deleted_at_stage: Dict[int, int] = {}
        self.hit_count: Dict[int, int] = {n: 0 for n in self.numbers}
        self.primes_used: List[int] = []
        self.stages: List[Dict] = []
        self.sqrt_limit: int = int(math.isqrt(end))

    @property
    def primes(self) -> List[int]:
        return [n for n in self.numbers if self.status.get(n) == "prime"]

    @property
    def crossed(self) -> List[int]:
        return [n for n in self.numbers if self.status.get(n) == "crossed"]


def run_sieve(start: int, end: int) -> SieveResult:
    if start < 1:
        start = 1
    if end < start:
        start, end = end, start

    r = SieveResult(start, end)

    if start <= 1 <= end:
        r.status[1] = "crossed"
        r.deleted_order.append(1)
        r.deleted_by[1] = 0
        r.deleted_at_stage[1] = 0

    for stage_num, p in enumerate(primes_up_to(r.sqrt_limit), start=1):
        r.primes_used.append(p)
        stage_crossed = []
        for n in r.numbers:
            if n == p:
                continue
            if n % p != 0:
                continue
            if r.status[n] == "crossed":
                r.hit_count[n] += 1
                continue
            r.status[n] = "crossed"
            r.deleted_order.append(n)
            r.deleted_by[n] = p
            r.deleted_at_stage[n] = stage_num
            r.hit_count[n] += 1
            stage_crossed.append(n)
        r.stages.append({
            "number": stage_num,
            "p": p,
            "crossed": stage_crossed,
            "crossed_count": len(stage_crossed),
        })

    return r


def compute_stats(result: SieveResult) -> Dict:
    primes = result.primes
    crossed = result.crossed
    even_primes = sum(1 for p in primes if p % 2 == 0)
    odd_primes = sum(1 for p in primes if p % 2 == 1)

    return {
        "range_start": result.start,
        "range_end": result.end,
        "sqrt_limit": result.sqrt_limit,
        "primes": primes,
        "crossed": crossed,
        "primes_count": len(primes),
        "crossed_count": len(crossed),
        "stages_count": len(result.stages),
        "primes_used": result.primes_used,
        "deleted_order": result.deleted_order,
        "first_crossed": result.deleted_order[0] if result.deleted_order else None,
        "second_crossed": result.deleted_order[1] if len(result.deleted_order) > 1 else None,
        "last_crossed": result.deleted_order[-1] if result.deleted_order else None,
        "smallest_prime": primes[0] if primes else None,
        "largest_prime": primes[-1] if primes else None,
        "even_primes_count": even_primes,
        "odd_primes_count": odd_primes,
        "sum_of_primes": sum(primes),
        "total_numbers": len(result.numbers),
        "prime_percentage": (len(primes) / len(result.numbers) * 100) if result.numbers else 0,
    }
