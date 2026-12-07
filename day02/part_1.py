from pathlib import Path

HASHMAP = {k: v for v, k in enumerate("roygbv")}

def parse(text: str) -> str:
    return text.strip()

def count_distance(data: str, start: str = "r") -> int:
    curr = start
    counter = 0
    for char in data:  # next - curr + 6
        if char == curr:
            counter += 6
        else:
            counter += (HASHMAP[char] - HASHMAP[curr] + 6) % 6
            curr = char
    return counter

def main() -> None:
    data = parse((Path(__file__).parent / "input.txt").read_text())
    print(count_distance(data))

if __name__ == "__main__":
    main()