# ID 2

from badge_defs.badges import Badge
from operator import countOf
import gfunc

def n_pairs(number):
    return countOf(gfunc.freqs(number).values(), 2)

def n_trips(number):
    return countOf(gfunc.freqs(number).values(), 3)


# WHAT THE FUCK IS THIS
badge_list = {
    "pair": Badge((2, 1), "Pair", 2, lambda x: n_pairs(x) == 1),
    "two_pair": Badge((2, 2), "Two Pair", 4, lambda x: n_pairs(x) == 2),
    "three_pair": Badge((2, 3), "Three Pair", 128, lambda x: n_pairs(x) == 3),
    "triple": Badge((2, 4), "Triple", 12, lambda x: n_trips(x) == 1),
    "two_triple": Badge((2, 6), "Two Triple", 1332, lambda x: n_trips(x) == 2),
    "full_house": Badge((2, 5), "Full House", 25, lambda x: (3 in gfunc.freqs(x).values()) and (2 in gfunc.freqs(x).values())),
    "fuller_house": Badge((2, 8), "Fuller House", 875, lambda x: (4 in gfunc.freqs(x).values()) and (2 in gfunc.freqs(x).values())),
    "4k": Badge((2, 7), "Four of a Kind", 111, lambda x: (4 in gfunc.freqs(x).values()) and (2 not in gfunc.freqs(x).values())),
    "5k": Badge((2, 9), "Five of a Kind", 2222, lambda x: (5 in gfunc.freqs(x).values())),
    "6k": Badge((2, 10), "Six of a Kind", 333333, lambda x: (6 in gfunc.freqs(x).values())),
    "unique": Badge((2, 0), "Unique", 6, lambda x: max(gfunc.freqs(x).values()) == 1)
}