import math
from pathlib import Path
import heapq


def parse(text: str) -> list[int]:
    return [int(line) for line in text.strip().splitlines()]


def main() -> None:
    data = parse((Path(__file__).parent / "input.txt").read_text())

    dct = {}
    for i in data:
        dct[i] = dct.get(i,0) + 1

    bottom_3 = heapq.nsmallest(3, dct, key=dct.get)

    print(math.prod(bottom_3))
     
        
if __name__ == "__main__":
    main()