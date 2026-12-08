from pathlib import Path

def parse(text: str) -> list[str]:
    return text.strip().splitlines()

def main() -> None:
    rows = parse((Path(__file__).parent / "input.txt").read_text())
    trees = [{c for c, ch in enumerate(row) if ch == "#"} for row in rows]

    total = 0
    for r1 in range(len(rows)):
        for r2 in range(r1 + 1, len(rows)):
            d = r2 - r1
            both = trees[r1] & trees[r2]
            total += sum(1 for c in both if c + d in both)
    print(total)

if __name__ == "__main__":
    main()