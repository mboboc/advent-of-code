
import re

# %%
from itertools import cycle

def compute_distance(line):
    idx = 0
    for char in line:            
        colors = {
            "r": 0,
            "o": 1,
            "y": 2,
            "g": 3,
            "b": 4,
            "v": 5
        }
        color = colors.get(char)
        
        nxt = color % 6
        curr = idx % 6
        if nxt > curr:
            idx = idx + ((nxt - curr) or 6)
        else:
            idx = idx + (6 - curr) + nxt

    return idx

def aoc_1():
    with open("inputs/2026_input_aoc_2.txt", "r", encoding="utf-8") as fd:
        line = fd.readlines()[0].strip()

        print(compute_distance(line))

aoc_1()

#%%
from collections import Counter, deque


def top(char):
    colors = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5
    }

    que = deque(colors.keys())
    que.rotate(-1 * colors.get(char) - 1)

    return list(reversed(list(que)))

top("o")

#%%
from itertools import repeat
def aoc_2():
    with open("inputs/2026_input_aoc_2.txt", "r", encoding="utf-8") as fd:
        line = fd.readlines()[0].strip()
        counter = Counter(line)
        first_char = "r"

        order = top(first_char)

        result = ""
        for elem in order:
            if not elem in counter:
                continue
            result += "".join(list(repeat(elem, counter.get(elem))))

        print(result)
        return compute_distance(result)

aoc_2()

# %%
