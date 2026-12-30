# ID 3, 4

import gfunc
from badges import Badge
from collections import Counter

def is_mcd(number, digit):
    mcd, _ = Counter(str(number)).most_common(1)[0]
    return mcd == digit

def is_most(number, digit):
    mcd, freq = Counter(str(number)).most_common(1)[0]
    return (mcd == digit) and freq >= 0.5 * gfunc.digit_count(number)

print(is_most(550000, 0))