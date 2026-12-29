from collections.abc import Callable
import json
class Badge:

    trash, common, uncommon, rare, epic, unique, mythic, legendary, unreal, infinity = 0, 1, 2, 3, 4, 5, 6, 7, 8, 9

    def __init__(self, id: str, name: str, tier: int, is_miracle: bool, is_hidden: bool, is_meta: bool, eep_value: int, generator: Callable[[int], bool]):
        self.id = id
        self.name = name
        self.tier = tier
        self.is_miracle = is_miracle
        self.is_hidden = is_hidden
        self.is_meta = is_meta
        self.eep_value = eep_value
        self.generator = generator
        match self.eep_value:
            case n if n >= 999999: self.rarity = Badge.infinity 
            case n if n >= 100000: self.rarity = Badge.unreal
            case n if n >= 10000: self.rarity = Badge.legendary
            case n if n >= 2000: self.rarity = Badge.mythic
            case n if n >= 1000: self.rarity = Badge.unique
            case n if n >= 100: self.rarity = Badge.epic
            case n if n >= 20: self.rarity = Badge.rare
            case n if n >= 10: self.rarity = Badge.uncommon
            case n if n >= 1: self.rarity = Badge.common
            case _: self.rarity = Badge.trash

        
    def has(self, number):
        if self.is_meta: return False
        return self.generator(number)

    def has_lookup(self, number):
        if self.is_meta: return False
        with open(f"{self.id}.json", "r") as f:
            return (number in json.load(f))
    