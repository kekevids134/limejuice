# ID 1

from badge_defs.badges import Badge
import json
with open("tables/algebraic.json", "r") as f:
    algebraic_lookup = json.load(f)

badge_list = {
    "algebraic": Badge((1, 1), "Algebraic", 1, lambda x: x in algebraic_lookup)
}