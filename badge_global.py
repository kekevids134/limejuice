from badges import Badge
import badge_defs.algebraic, badge_defs.pairs
import gfunc
from operator import countOf

badge_global = {}

badge_global |= badge_defs.algebraic.badge_list
badge_global |= badge_defs.pairs.badge_list

print(badge_global["unique"].has(340216))

