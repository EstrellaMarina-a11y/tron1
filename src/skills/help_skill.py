"""
Help Skill
Provides information about available commands and skills
"""

from typing import Dict, Any
from .base_skill import BaseSkill


class HelpSkill(BaseSkill):
    """Provides help and information about available commands"""

    def __init__(self):
        """Initialize the help skill"""
        super().__init__(
            name="Help",
            description="Provides information about available commands",
        )

    def execute(self, entities: Dict[str, Any]) -> str:
        """
        Execute the help skill

        Args:
            entities (Dict): Extracted entities (unused)

        Returns:
            str: Help information
        """
        help_text = """
🌤️ Weather:
   - "What's the weather?"
   - "Will it rain tomorrow?"

📅 Calendar:
   - "What events do I have today?"
   - "Schedule a meeting"

💻 System Info:
   - "Check system status"
   - "How much CPU is being used?"

🏠 Smart Home:
   - "Turn on the lights"
   - "Set temperature to 22 degrees"

💡 Other:
   - "Help" - Show this help menu
   - "Goodbye" - Exit the assistant
        """
        return help_text
