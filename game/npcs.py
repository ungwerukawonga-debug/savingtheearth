from dataclasses import dataclass, field
from typing import Optional, List, Dict

@dataclass
class NPC:
    id: str
    name: str
    description: str
    dialogue: Dict[str, str] # state -> message
    current_state: str = "default"
    gives_item_id: Optional[str] = None
    required_item_id: Optional[str] = None # Item needed to progress dialogue/get item
    blocks_exit: Optional[str] = None # Direction blocked (e.g., "north")
    is_ally: bool = False
    recruited: bool = False

    def talk(self, player) -> str:
        """
        Interacts with the player. 
        Returns the dialogue string.
        Side effects: may give item, recruit ally, or unblock exit.
        """
        response = ""
        
        # Check if already recruited or quest done
        if self.recruited:
            return self.dialogue.get("recruited", "I'm ready to help.")
        
        if self.current_state == "done":
             return self.dialogue.get("done", "Hello again.")

        # Logic for specific interactions
        if self.required_item_id:
            if player.has_item(self.required_item_id):
                self.current_state = "satisfied"
                response = self.dialogue.get("satisfied", "Thank you!")
                # Consume item if needed? For now, let's say showing it is enough or handled by logic
                # But spec says "bribe (an item)" so maybe consume. 
                # Let's keep it simple: if they have it, we proceed.
                
                if self.gives_item_id:
                    success, msg = player.add_item(self.gives_item_id)
                    response += f"\n{msg}"
                    if success:
                        self.gives_item_id = None # Given
                
                if self.is_ally and not self.recruited:
                    player.add_ally(self)
                    self.recruited = True
                    response += f"\n{self.name} has joined your cause!"
                
                if self.blocks_exit:
                    response += f"\nThe way {self.blocks_exit} is now clear."
                    self.blocks_exit = None
                
                self.current_state = "done"
                return response
            else:
                return self.dialogue.get("default", "I need something.")
        
        # No requirement, just talking or recruiting
        response = self.dialogue.get("default", "Hello.")
        
        if self.gives_item_id:
             # Simple gift
            success, msg = player.add_item(self.gives_item_id)
            response += f"\n{msg}"
            if success:
                self.gives_item_id = None
        
        if self.is_ally and not self.recruited:
             player.add_ally(self)
             self.recruited = True
             response += f"\n{self.name} has joined your cause!"
        
        if self.blocks_exit:
             # If no requirement, maybe just talking clears it? 
             # Or maybe it stays blocked until specific logic.
             # For now, assume if no requirement, talking clears it (e.g. Guard lets you pass after chat)
             response += f"\nThe way {self.blocks_exit} is now clear."
             self.blocks_exit = None

        self.current_state = "done"
        return response

def create_npcs():
    return {
        "guard": NPC(
            id="guard",
            name="City Guard",
            description="A stern guard blocking the road.",
            dialogue={
                "default": "Halt! You cannot pass to the Lab without authorization.",
                "satisfied": "Ah, you have the clearance. Go ahead.",
                "done": "Move along."
            },
            blocks_exit="east", # Blocks way to EUROPE_LAB from CITY
            required_item_id="healing_herb"
        ),
        "engineer": NPC(
            id="engineer",
            name="Chief Engineer",
            description="A busy engineer working on machinery.",
            dialogue={
                "default": "I can't leave, I lost my wrench!",
                "satisfied": "You found it! Thanks. I'll help you fix the world.",
                "recruited": "Let's get to the platform."
            },
            is_ally=True,
            required_item_id="wrench" # Needs wrench to join
        ),
        "activist": NPC(
            id="activist",
            name="Environmental Activist",
            description="A passionate campaigner for the planet.",
            dialogue={
                "default": "The world is dying. We need to act! I'll join you.",
                "done": "We must hurry."
            },
            is_ally=True
        )
    }
