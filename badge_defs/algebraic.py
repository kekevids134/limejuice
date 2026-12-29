from badges import Badge
import json
with open("tables/algebraic.json", "r") as f:
    algebraic_lookup = json.load(f)

badge_list = {
    "algebraic": Badge("algebraic", "Algebraic", 1, False, False, False, 2, lambda x: x in algebraic_lookup)
}