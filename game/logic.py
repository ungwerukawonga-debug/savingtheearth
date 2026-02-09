from dataclasses import dataclass
from typing import List, Tuple
from .player import Player
from .items import Item
from .npcs import NPC

@dataclass
class ActionResult:
    message: str
    quit_requested: bool = False

def get_available_actions(player: Player, world: dict) -> List[str]:
    loc = world[player.location]
    actions = []
    
    # Movement
    for direction in loc["exits"]:
        actions.append(f"move {direction}")
    
    # Look
    actions.append("look")
    
    # Pick up items
    for item_id in loc["items"]:
        actions.append(f"pick {item_id}")
    
    # Speak to NPCs
    for npc_id in loc["npcs"]:
        actions.append(f"speak {npc_id}")
    
    # Check bag
    actions.append("check bag")
    
    # Use items
    if player.bag:
        for item_id in player.bag:
            actions.append(f"use {item_id}")
            
    actions.append("quit")
    return actions

def handle_action(input_str: str, player: Player, world: dict, item_lookup: dict, npc_lookup: dict) -> ActionResult:
    tokens = input_str.lower().strip().split()
    if not tokens:
        return ActionResult("Please enter a command.")
    
    command = tokens[0]
    current_loc = world[player.location]
    
    # MOVE
    if command == "move":
        if len(tokens) < 2:
            return ActionResult("Move where?")
        direction = tokens[1]
        
        if direction not in current_loc["exits"]:
            return ActionResult("You can't go that way.")
        
        next_loc_id = current_loc["exits"][direction]
        next_loc = world[next_loc_id]
        
        # Check locked
        if next_loc.get("locked"):
            key_id = next_loc.get("key_id")
            if key_id and player.has_item(key_id):
                # Unlock
                next_loc["locked"] = False
                player.remove_item(key_id)
                player.move_to(next_loc_id)
                return ActionResult(f"You used the {item_lookup[key_id].name} to unlock the door. You enter {next_loc['name']}.")
            else:
                return ActionResult("The way is locked. You need a key.")
        
        player.move_to(next_loc_id)
        return ActionResult(f"You moved to {next_loc['name']}.")

    # LOOK
    if command == "look":
        # UI handles description, but we can return a specific message if needed
        # Or just re-display location in main loop. 
        # Let's return a description string.
        desc = current_loc["description"]
        if current_loc["items"]:
            names = [item_lookup[i].name for i in current_loc["items"]]
            desc += f"\nItems here: {', '.join(names)}"
        if current_loc["npcs"]:
            names = [npc_lookup[n].name for n in current_loc["npcs"]]
            desc += f"\nPeople here: {', '.join(names)}"
        return ActionResult(desc)

    # PICK
    if command == "pick":
        if len(tokens) < 2:
            return ActionResult("Pick what?")
        target_id = tokens[1]
        
        # Allow picking by name or id? Spec says "pick <item_id or item name>"
        # Let's try to match ID first, then name.
        
        found_id = None
        if target_id in current_loc["items"]:
            found_id = target_id
        else:
            # Try to match name partially
            for i_id in current_loc["items"]:
                if target_id in item_lookup[i_id].name.lower().split(): # simple match
                    found_id = i_id
                    break
        
        if found_id:
            success, msg = player.add_item(found_id)
            if success:
                current_loc["items"].remove(found_id)
            return ActionResult(msg)
        else:
            return ActionResult("You don't see that here.")

    # SPEAK
    if command == "speak":
        if len(tokens) < 2:
            return ActionResult("Speak to whom?")
        target_id = tokens[1]
        
        found_id = None
        if target_id in current_loc["npcs"]:
            found_id = target_id
        else:
             for n_id in current_loc["npcs"]:
                if target_id in npc_lookup[n_id].name.lower().split():
                    found_id = n_id
                    break
        
        if found_id:
            npc = npc_lookup[found_id]
            response = npc.talk(player)
            return ActionResult(f"{npc.name}: \"{response}\"")
        else:
            return ActionResult("No one by that name here.")

    # CHECK BAG
    if command == "check" and len(tokens) > 1 and tokens[1] == "bag":
        return ActionResult(player.get_inventory_display(item_lookup))

    # USE
    if command == "use":
        if len(tokens) < 2:
            return ActionResult("Use what?")
        target_id = tokens[1]
        
        if not player.has_item(target_id):
            return ActionResult("You don't have that item.")
        
        item = item_lookup[target_id]
        
        # Check usability
        if item.is_usable_at(player.location):
            # Apply effect
            # Most items just "work" if they are in the right place.
            # Specific logic for end game or specific interactions can be here.
            
            msg = f"You used the {item.name}."
            if item.consumable:
                player.remove_item(target_id)
                msg += " It has been consumed."
            
            # Special case: Rope/Wrench/etc might have specific effects on world state?
            # For now, just generic use unless it's a key (handled in move) or end game items.
            
            return ActionResult(msg)
        else:
            return ActionResult(f"You can't use the {item.name} here.")

    # QUIT
    if command == "quit":
        return ActionResult("Goodbye!", quit_requested=True)

    return ActionResult("Unknown command.")

def check_end_condition(player: Player, world: dict) -> bool:
    """
    Checks if the player has won.
    Win condition: At FINAL_PLATFORM, with Solar Module, CryoChip, Power Core, 
    Rare Seed (maybe used?), and at least 2 allies.
    """
    if player.location != "FINAL_PLATFORM":
        return False
    
    required_items = ["solar_module", "cryochip", "power_core", "rare_seed"]
    # Note: If items are consumed upon use, we might need to check if they were used.
    # But for simplicity, let's say they need to be in the bag OR used at the location.
    # Since we don't track "used at location" easily without more state, 
    # let's assume they must be in the bag to be "assembled" at the end.
    # OR, we can make them NOT consumable, so player just needs to have them.
    # My item definitions made some consumable. Let's adjust or assume they are used *now* to win.
    
    # Let's check if player HAS them.
    for item in required_items:
        if not player.has_item(item):
            return False
            
    if len(player.allies) < 2:
        return False
        
    return True
