
import re

# %%

import math
from collections import Counter

def aoc_1():
    with open("inputs/2026_input_aoc_1.txt", "r", encoding="utf-8") as fd:
        lines = fd.readlines()
        nums = map(lambda x: int(x.strip()), lines)
        countr = Counter(nums)
        winners = countr.most_common(3)
        
        return math.prod(value for value, count in winners)



aoc_1()

#%%
def aoc_2():
    with open("inputs/2026_input_aoc_1.txt", "r", encoding="utf-8") as fd:
        lines = fd.readlines()
        nums = map(lambda x: int(x.strip()), lines)
        countr = Counter(nums)
        winners = countr.most_common()[::-1][:3]
        
        return math.prod(value for value, count in winners)

aoc_2()

# %%
