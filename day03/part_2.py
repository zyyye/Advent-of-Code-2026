from pathlib import Path

Tree = tuple[int, int]


def parse(text: str) -> tuple[set[Tree], int]:
    rows = text.strip().splitlines()
    trees = {
        (r, c)
        for r, row in enumerate(rows)
        for c, ch in enumerate(row)
        if ch == "#"
    }
    size = min(len(rows), len(rows[0]))
    return trees, size


def count_squares(trees: set[Tree], size: int) -> int:
    total = 0
    for r, c in trees:
        for a in range(1, size):
            for b in range(0, size - a):
                if (
                    (r + a, c + b) in trees
                    and (r + a - b, c + a + b) in trees
                    and (r - b, c + a) in trees
                ):
                    total += 1
    return total


def main() -> None:
    trees, size = parse((Path(__file__).parent / "input.txt").read_text())
    print(count_squares(trees, size))


if __name__ == "__main__":
    main()