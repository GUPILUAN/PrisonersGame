from Entity import Prisoner, Box
from random import randint, randbytes

POSSIBLE_STEPS: int = 50

prisoners: list[Prisoner] = [
    Prisoner(randbytes(10).decode("utf-8", "ignore"), randint(0, 400), i + 1)
    for i in range(100)
]

n_used: list[int] = []

boxes: list[Box] = []


while True:
    if len(n_used) == len(prisoners):
        break
    n: int = randint(1, 100)
    if n in n_used:
        continue
    boxes.append(Box(n))
    n_used.append(n)


def search(boxes: list[Box], original: int, step: int = 1) -> bool:
    return deep_search(boxes, original, original, step)


def deep_search(boxes: list[Box], original: int, n: int, step: int) -> bool:
    if step > POSSIBLE_STEPS:
        print(f"Exceeded maximum steps ({POSSIBLE_STEPS}).")
        return False
    print("-" * 50)
    print(f"Searching for {n}...")
    print(f"Step {step}: Checking box {n}...")
    print(f"Box {n} contains number {boxes[n - 1]._number}.")
    if original == boxes[n - 1]._number:
        print(f"Found {original} in box {n}!, Required steps: {step}")
        return True
    return deep_search(boxes, original, boxes[n - 1]._number, step + 1)
