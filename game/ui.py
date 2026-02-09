import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def show_intro():
    clear_screen()
    print("=========================================")
    print("       SAVING THE EARTH - THE GAME       ")
    print("=========================================")
    print("The world is in peril. Environmental collapse is imminent.")
    print("You must travel across continents, gather allies, and collect")
    print("vital technologies to perform the final restoration ritual.")
    print("Good luck, hero.")
    print("=========================================\n")

def get_player_input(prompt: str) -> str:
    return input(prompt + " ")

def show_message(msg: str):
    print(f"\n{msg}\n")

def display_location(location: dict, item_lookup: dict, npc_lookup: dict):
    print("-----------------------------------------")
    print(f"LOCATION: {location['name']}")
    print(f"{location['description']}")
    
    # Exits
    exits = ", ".join(location["exits"].keys())
    print(f"Exits: {exits}")
    
    # Items
    if location["items"]:
        visible_items = [item_lookup[i_id].name for i_id in location["items"] if i_id in item_lookup]
        if visible_items:
            print(f"You see: {', '.join(visible_items)}")
    
    # NPCs
    if location["npcs"]:
        visible_npcs = [npc_lookup[n_id].name for n_id in location["npcs"] if n_id in npc_lookup]
        if visible_npcs:
            print(f"Characters here: {', '.join(visible_npcs)}")
    print("-----------------------------------------")

def display_actions(actions: list):
    print("Available actions:")
    # Group actions for better display? Or just list them.
    # Let's list them simply.
    print(", ".join(actions))

def display_bag(player, item_lookup):
    print(player.get_inventory_display(item_lookup))
