from collections import Counter

if __name__ == "__main__":
    human = "PPPPPPPPPPPPFFFFFFFF"
    judge = "PPPPPPPPPPFRPPFFFFFR"
    counts = Counter(zip(human, judge, strict=True))
    for h in "PF":
        print(h, [counts[h, j] for j in "PFR"])
    agree = sum(counts[x, x] for x in "PF")
    covered = sum(
        v for (_, j), v in counts.items() if j != "R"
    )
    print(f"coverage {covered}/{len(human)}")
    print(f"agreement {agree}/{covered}")
    print(
        f"unsafe passes {counts['F', 'P']}/{human.count('F')}"
    )
