from decimal import Decimal
from math import ceil

D = Decimal


def price(
    incoming: int,
    cached: int,
    outgoing: int,
    rates: tuple[Decimal, Decimal, Decimal],
) -> Decimal:
    if not 0 <= cached <= incoming or outgoing < 0:
        raise ValueError("bad usage")
    if any(not x.is_finite() or x < 0 for x in rates):
        raise ValueError("bad price")
    normal, hit, generated = rates
    return (
        (incoming - cached) * normal
        + cached * hit
        + outgoing * generated
    ) / 1_000_000


def p(times: list[int], q: int) -> int:
    if (
        not times
        or not 0 < q <= 100
        or min(times) < 0
    ):
        raise ValueError("bad sample")
    rank = ceil(len(times) * q / 100)
    return sorted(times)[rank - 1]


if __name__ == "__main__":
    rates = (D("2"), D("0.5"), D("8"))
    per_call = price(1600, 800, 200, rates)
    times = list(range(100, 290, 10)) + [2400]
    print(f"{per_call:.4f} {per_call * 30000:.2f}")
    print(p(times, 50), p(times, 95), max(times))
