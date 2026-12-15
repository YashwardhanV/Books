from math import exp, log


def log_odds(win: float, lose: float) -> float:
    return log(win) - log(lose)


def preference(
    win: float, lose: float, ref: tuple[float, float]
) -> float:
    gap = log_odds(win, lose) - log_odds(*ref)
    return log(1 + exp(-0.5 * gap))


ref = (0.2, 0.2)
for pair in (ref, (0.4, 0.1), (0.1, 0.025), (0.1, 0.4)):
    print(pair, round(preference(*pair, ref), 4))
