# Saving the Earth

A text-based adventure game where you travel the world to save the planet from environmental collapse.

## Installation

1.  Ensure you have Python 3.10 or higher installed.
2.  Clone or download this repository.
3.  Navigate to the project directory:
    ```bash
    cd savingtheearth
    ```

## How to Play

Run the game using Python from the project root:

```bash
python run_game.py
```

### Controls

-   **Movement**: `move <direction>` (e.g., `move north`, `move east`)
-   **Look**: `look` (inspect current location)
-   **Pick Up**: `pick <item>` (e.g., `pick healing_herb`)
-   **Speak**: `speak <npc>` (e.g., `speak guard`)
-   **Check Bag**: `check bag`
-   **Use Item**: `use <item>` (e.g., `use rusted_key`)
-   **Quit**: `quit`

### Goal

Travel to different locations, collect the 4 essential items (Solar Module, CryoChip, Power Core, Rare Seed), recruit allies (Engineer, Activist), and return to the **Final Platform** to save the Earth.

## Testing

To run the automated tests:

```bash
python game/tests.py
```

## Credits

Created by Antigravity.
