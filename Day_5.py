"""Advent of Code 2026, Day 5: Rhythmic Factory (fancy microwave)."""


def press(v: int, b: str) -> int:
    s = str(v)
    if b == "oct":
        return int(oct(v)[2:])
    if b == "bksp":
        return int(s[:-1]) if len(s) > 1 else 0
    if b.startswith("*"):
        return v * int(b[1:])
    if b.startswith("/"):
        return v // int(b[1:])
    if "->" in b:
        a, c = b.split("->")
        return int(s.replace(a, c))
    # plain digit button: append, or replace a displayed 0
    return int(b) if v == 0 else int(s + b)


def solve(buttons: list[str], presses: int = 3) -> int:
    seen = {0}
    frontier = {0}
    for _ in range(presses):
        frontier = {press(v, b) for v in frontier for b in buttons}
        seen |= frontier
    return sum(seen)


def parse(text: str) -> list[str]:
    return [tok.strip("[]") for tok in text.split()]


if __name__ == "__main__":
    example = parse("[9] [*9] [/2] [1->9] [oct] [bksp]")
    assert solve(example) == 4268

    puzzle = parse("[oct] [1->9] [*9] [*5] [/3] [6] [bksp] [9] [0->2]")
    print(solve(puzzle))  # 22644