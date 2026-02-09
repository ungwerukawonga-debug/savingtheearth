from dataclasses import dataclass, field
from typing import List, Union

@dataclass
class Item:
    id: str
    name: str
    description: str
    usable_in: Union[List[str], str]  # List of location IDs or "global"
    consumable: bool = False
    
    def is_usable_at(self, location_id: str) -> bool:
        if self.usable_in == "global":
            return True
        return location_id in self.usable_in

def create_items():
    """Factory function to create all game items."""
    items = {
        "healing_herb": Item(
            id="healing_herb",
            name="Healing Herb",
            description="A medicinal herb found in the forest. It smells refreshing.",
            usable_in="global",
            consumable=True
        ),
        "rusted_key": Item(
            id="rusted_key",
            name="Rusted Key",
            description="An old iron key, covered in rust but sturdy.",
            usable_in=["MOUNTAIN_PASS", "UNDERGROUND_BUNKER"], # Used at the door (which is at MOUNTAIN_PASS exit or UNDERGROUND_BUNKER entrance)
            consumable=True
        ),
        "solar_module": Item(
            id="solar_module",
            name="Solar Module",
            description="A high-efficiency solar panel prototype.",
            usable_in=["FINAL_PLATFORM"],
            consumable=False
        ),
        "wrench": Item(
            id="wrench",
            name="Wrench",
            description="A heavy-duty adjustable wrench.",
            usable_in=["UNDERGROUND_BUNKER", "FINAL_PLATFORM"],
            consumable=False
        ),
        "rare_seed": Item(
            id="rare_seed",
            name="Rare Seed",
            description="A glowing seed from a rare ecosystem.",
            usable_in=["FINAL_PLATFORM"],
            consumable=True
        ),
        "cryochip": Item(
            id="cryochip",
            name="CryoChip",
            description="A processor kept at near-zero temperatures.",
            usable_in=["FINAL_PLATFORM"],
            consumable=False
        ),
        "power_core": Item(
            id="power_core",
            name="Power Core",
            description="A pulsating core of pure energy.",
            usable_in=["FINAL_PLATFORM"],
            consumable=False
        )
    }
    return items
