from pathlib import Path
from part_1 import count_distance, parse

def parse(text: str) -> str:
    return text.strip()

def main() -> None:
    data = parse((Path(__file__).parent / "input.txt").read_text())

    moves = {}
    for i in data:
        moves[i] = moves.get(i, 0) + 1
 
    data = ""
    for i in "rvbgyo":
        data += i * moves.get(i, 0)

    print(count_distance(data))



if __name__ == "__main__":
    main()