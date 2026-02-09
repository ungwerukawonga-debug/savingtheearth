from typing import List, Set, Tuple
from .items import Item
from .npcs import NPC

class Player:
    def __init__(self, name: str, location_id: str):
        self.name = name
        self.location = location_id
        self.bag: List[str] = [] # List of item IDs
        self.allies: List[str] = [] # List of NPC IDs
        self.visited: Set[str] = {location_id}
        self.max_bag_size = 4

    def add_item(self, item_id: str) -> Tuple[bool, str]:
        """Attempts to add an item to the bag."""
        if len(self.bag) >= self.max_bag_size:
            return False, "Your bag is full! You can't carry any more items."
        
        self.bag.append(item_id)
        return True, f"You picked up the {item_id}." # Caller should replace ID with name if possible

    def remove_item(self, item_id: str) -> bool:
        """Removes an item from the bag."""
        if item_id in self.bag:
            self.bag.remove(item_id)
            return True
        return False

    def has_item(self, item_id: str) -> bool:
        """Checks if player has an item."""
        return item_id in self.bag

    def add_ally(self, npc: NPC):
        """Adds an NPC to allies."""
        if npc.id not in self.allies:
            self.allies.append(npc.id)

    def move_to(self, location_id: str):
        """Updates player location."""
        self.location = location_id
        self.visited.add(location_id)

    def get_inventory_display(self, item_lookup: dict) -> str:
        """Returns a formatted string of inventory contents."""
        if not self.bag:
            return "Your bag is empty."
        
        items_names = []
        for i_id in self.bag:
            item = item_lookup.get(i_id)
            name = item.name if item else i_id
            items_names.append(name)
        
        return "Bag contents: " + ", ".join(items_names)
