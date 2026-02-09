from .world import create_world
from .items import create_items
from .npcs import create_npcs
from .player import Player
from . import ui
from . import logic

def main():
    # Initialize Game Data
    world = create_world()
    items = create_items()
    npcs = create_npcs()
    
    # Link items and NPCs to world (if needed beyond ID references)
    # Our world dict uses IDs, so we just need the lookups passed to UI/Logic.
    
    ui.show_intro()
    
    player_name = ui.get_player_input("Enter your character name:")
    if not player_name:
        player_name = "Hero"
        
    player = Player(player_name, "HUB")
    
    ui.show_message(f"Welcome, {player.name}. Your journey begins now.")
    
    while True:
        current_loc = world[player.location]
        
        # Display State
        ui.display_location(current_loc, items, npcs)
        
        # Get Options
        actions = logic.get_available_actions(player, world)
        ui.display_actions(actions)
        
        # Input
        choice = ui.get_player_input("What do you do?")
        
        # Process
        result = logic.handle_action(choice, player, world, items, npcs)
        ui.show_message(result.message)
        
        if result.quit_requested:
            break
            
        # Check Win
        if logic.check_end_condition(player, world):
            ui.show_message("CONGRATULATIONS! You have assembled the team and the technology to save the Earth!")
            ui.show_message("The world is safe once more, thanks to you.")
            break

if __name__ == "__main__":
    main()
