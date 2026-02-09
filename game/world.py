from typing import Dict, Any
from .items import create_items
from .npcs import create_npcs

def create_world() -> Dict[str, Any]:
    """
    Creates the game world structure.
    Returns a dictionary of location IDs to location data.
    """
    
    # Initialize items and NPCs to place them
    # Note: In a real engine we might want a separate manager, 
    # but here we'll just define their initial positions in the location dict.
    
    world = {
        "HUB": {
            "name": "Home Village",
            "description": "Your home village in Africa. The elders have gathered here. A platform for the final ritual stands ready.",
            "exits": {"north": "FOREST", "east": "CITY", "final": "FINAL_PLATFORM"},
            "items": [],
            "npcs": []
        },
        "FOREST": {
            "name": "Dense Forest",
            "description": "A lush forest teeming with life, though some trees look sickly.",
            "exits": {"south": "HUB", "east": "RIVER"},
            "items": ["healing_herb"],
            "npcs": []
        },
        "RIVER": {
            "name": "Muddy River",
            "description": "A river flowing rapidly. Something glints in the mud.",
            "exits": {"west": "FOREST", "north": "MOUNTAIN_PASS"},
            "items": ["rusted_key"],
            "npcs": []
        },
        "CITY": {
            "name": "Regional City",
            "description": "A bustling city. The road to the east is blocked by a checkpoint.",
            "exits": {"west": "HUB", "east": "EUROPE_LAB", "south": "AMERICA_CITY"},
            "items": [],
            "npcs": ["guard"] # Guard blocks east
        },
        "EUROPE_LAB": {
            "name": "European Research Lab",
            "description": "A high-tech facility powered by renewable energy.",
            "exits": {"west": "CITY", "north": "POLAR_STATION"},
            "items": ["solar_module"],
            "npcs": []
        },
        "AMERICA_CITY": {
            "name": "Metropolis",
            "description": "A massive city of skyscrapers.",
            "exits": {"north": "CITY", "west": "OCEANIA_ISLE"},
            "items": [],
            "npcs": ["activist"]
        },
        "OCEANIA_ISLE": {
            "name": "Remote Island",
            "description": "A beautiful island with unique flora.",
            "exits": {"east": "AMERICA_CITY"},
            "items": ["rare_seed"],
            "npcs": []
        },
        "ASIA_FACTORY": {
            "name": "Industrial Factory",
            "description": "A massive factory complex.",
            "exits": {"west": "MOUNTAIN_PASS"}, # Connected via mountain pass for variety
            "items": ["wrench"],
            "npcs": ["engineer"]
        },
        "POLAR_STATION": {
            "name": "Polar Outpost",
            "description": "Freezing cold research station.",
            "exits": {"south": "EUROPE_LAB"},
            "items": ["cryochip"],
            "npcs": []
        },
        "MOUNTAIN_PASS": {
            "name": "Treacherous Pass",
            "description": "A dangerous path through the mountains. A heavy door blocks the way north.",
            "exits": {"south": "RIVER", "east": "ASIA_FACTORY", "north": "UNDERGROUND_BUNKER"},
            "items": [],
            "npcs": []
        },
        "UNDERGROUND_BUNKER": {
            "name": "Underground Bunker",
            "description": "A dark, secure bunker from a past era.",
            "exits": {"south": "MOUNTAIN_PASS"},
            "items": ["power_core"],
            "npcs": [],
            "locked": True,
            "key_id": "rusted_key"
        },
        "FINAL_PLATFORM": {
            "name": "Assembly Platform",
            "description": "The place where the world can be saved. Place the items here.",
            "exits": {"hub": "HUB"},
            "items": [],
            "npcs": []
        }
    }
    return world
