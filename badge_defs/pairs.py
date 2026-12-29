from badges import Badge
from operator import countOf
import gfunc

def n_pairs(number):
    return countOf(gfunc.freqs(number).values(), 2)

def n_trips(number):
    return countOf(gfunc.freqs(number).values(), 3)


# WHAT THE FUCK IS THIS
badge_list = {
    "pair": Badge("pair", "Pair", 0, False, False, False, 2, lambda x: n_pairs(x) == 1),
    "two_pair": Badge("two_pair", "Two Pair", 0, False, False, False, 4, lambda x: n_pairs(x) == 2),
    "three_pair": Badge("three_pair", "Three Pair", 0, False, False, False, 128, lambda x: n_pairs(x) == 3),
    "triple": Badge("triple", "Triple", 0, False, False, False, 12, lambda x: n_trips(x) == 1),
    "two_triple": Badge("two_triple", "Two Triple", 0, False, False, False, 1332, lambda x: n_trips(x) == 2),
    "full_house": Badge("full_house", "Full House", 0, False, False, False, 25, lambda x: (3 in gfunc.freqs(x).values()) and (2 in gfunc.freqs(x).values())),
    "fuller_house": Badge("fuller_house", "Fuller House", 0, False, False, False, 875, lambda x: (4 in gfunc.freqs(x).values()) and (2 in gfunc.freqs(x).values())),
    "4k": Badge("4k", "Four of a Kind", 0, False, False, False, 111, lambda x: (4 in gfunc.freqs(x).values()) and (2 not in gfunc.freqs(x).values())),
    "5k": Badge("5k", "Five of a Kind", 0, False, False, False, 2222, lambda x: (5 in gfunc.freqs(x).values())),
    "6k": Badge("6k", "Six of a Kind", 0, False, False, False, 333333, lambda x: (6 in gfunc.freqs(x).values())),
    "unique": Badge("unique", "Unique", 0, False, False, False, 6, lambda x: max(gfunc.freqs(x).values()) == 1)
}