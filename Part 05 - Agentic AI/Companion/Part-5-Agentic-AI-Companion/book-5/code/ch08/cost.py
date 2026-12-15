from decimal import Decimal as D


def cost(
    requests: int, inputs: int, outputs: int
) -> D:
    prompt = D("0.50") * inputs
    answer = D("2.00") * outputs
    return requests * (prompt + answer) / 1_000_000


if __name__ == "__main__":
    for n in (1_000, 10_000, 50_000):
        hosted = cost(n, 1600, 200)
        local = D(12) + n * D("0.0002")
        print(
            f"{n} hosted {hosted:.2f} local {local:.2f}"
        )
