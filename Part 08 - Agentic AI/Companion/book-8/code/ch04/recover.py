from dataclasses import dataclass


@dataclass
class Breaker:
    failures: int = 0
    resume_at: int = 0

    def allow(self, now: int) -> bool:
        return now >= self.resume_at

    def finish(self, now: int, ok: bool) -> None:
        self.failures = 0 if ok else self.failures + 1
        self.resume_at = now + 500 if self.failures >= 2 else 0


def fake_model(needed: int, limit: int) -> tuple[int, bool]:
    return min(needed, limit), needed <= limit


def read(
    start: int, delays: tuple[int, ...], circuit: Breaker
) -> tuple[str, int]:
    if not circuit.allow(start):
        return "open", 0
    spent = 0
    for i, delay in enumerate(delays[:2]):
        wait = 30 if i else 0
        room = 250 - spent - wait
        if room <= 0:
            break
        used, ok = fake_model(delay, min(room, 150))
        spent += wait + used
        if ok:
            circuit.finish(start + spent, True)
            return "verified", spent
    circuit.finish(start + spent, False)
    return "degraded", spent


if __name__ == "__main__":
    state = Breaker()
    for t in (0, 300, 600, 1100):
        times = (400, 200) if t < 1000 else (40,)
        print(t, *read(t, times, state))
