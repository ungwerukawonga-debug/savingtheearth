# Project Specification: Saving the Earth

## Introduction
Build a single-player text-based Python game where the player (named by the user) navigates a simulated world (at least 10 distinct positions), picks up and stores up to 4 items in a bag, interacts with NPCs and objects, and uses items to progress until they reach the end (save the earth). Must be modular, include at least one class, accept user input for choices, allow revisiting positions, and include complete documentation and testing evidence.

## Outcomes
- Prompt user for character name and start the game.
- Present player's current position and possible actions (move directions, look, pick up, speak, use item, check bag).
- Allow pickup and storage of up to 4 items (bag enforces limit).
- At least 10 unique locations and 5 collectible items.
- Items are identifiable and usable in context (e.g., key unlocks door).
- Player can backtrack to previous locations.
- Program uses modular structure and at least one class (e.g., Player or Item).
- Comprehensive documentation: success criteria, decomposition, pseudocode, code listing, screenshots, test log, installation and user guide, commented code and subprogram purpose.

## Success Criteria
1. Game starts and allows user to enter player name.
2. Bag data structure enforces max 4 items; attempting to pick a 5th item shows message and blocks pickup.
3. Game displays current location and possible actions on each turn.
4. Player can move among at least 10 unique positions; movements are tracked and revisitable.
5. At least 5 collectable items exist, each with unique names and descriptions.
6. Items can be picked up and used in appropriate contexts (example: key used to open locked door).
7. There is at least one NPC that must be conversed with to progress.
8. Game ends with a clear end condition (earth saved) that requires player interaction and item/NPC use.
9. Program organized into modules (separate files) and contains at least one class with methods.
10. Test log contains normal, extreme, and invalid tests with screenshots and pass/fail outcomes.
11. Installation & user guide enables a new user to run the game.
12. Technical documentation explains each function/module and lists required libraries.

## Game Story & Design
**Theme:** “Saving the Earth” — the player collects allies and items across continents and coordinates them to reverse an environmental disaster.
**Short Arc:** Player starts in a homeland village (Africa). A message: environmental imbalance. Player must travel to other continents to acquire items/allies. At the end, player returns to central hub to assemble allies and use items to complete final ritual/tech fix to save the earth.

## World Layout
**Positions:**
1. HUB (Home Village, Africa)
2. FOREST (Local forest near HUB)
3. RIVER (River near HUB)
4. CITY (Regional City)
5. EUROPE_LAB (Research Lab)
6. ASIA_FACTORY (Factory)
7. OCEANIA_ISLE (Island)
8. AMERICA_CITY (Metropolis)
9. POLAR_STATION (Research outpost)
10. MOUNTAIN_PASS (Treacherous pass)
11. UNDERGROUND_BUNKER (Locked door)
12. FINAL_PLATFORM (Assembly site)

**Items:**
- Healing Herb (FOREST)
- Rusted Key (RIVER)
- Solar Module (EUROPE_LAB)
- Wrench (ASIA_FACTORY)
- Rare Seed (OCEANIA_ISLE)
- CryoChip (POLAR_STATION)
- Power Core (UNDERGROUND_BUNKER)

## Data Structures
- **World Map:** Dictionary of locations.
- **Bag:** List (max 4 items).
- **Player:** Class with name, location, bag, allies.
- **Item:** Class with properties.
- **NPC:** Class with dialogue and interactions.

## Decomposition
- **Input/Output Layer (UI):** Present choices, read commands.
- **World Model:** Map, items, NPCs.
- **Player Model:** Bag, inventory, position.
- **Movement & Navigation:** Logic for moving.
- **Interaction System:** Picking, talking, using.
- **Game Logic:** Win condition, state management.

## Module Responsibilities
- `main.py`: Entry point, game loop.
- `world.py`: World creation.
- `player.py`: Player class.
- `items.py`: Item class.
- `npcs.py`: NPC class.
- `ui.py`: I/O functions.
- `logic.py`: Game logic.
- `tests.py`: Test harness.

## Installation & User Guide
**Requirements:** Python 3.10+
**Run:** `python run_game.py`
**Controls:**
- `move <direction>`
- `look`
- `pick <item>`
- `speak <npc>`
- `check bag`
- `use <item>`
- `quit`
