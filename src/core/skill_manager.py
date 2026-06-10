"""
Skill Manager Module
Manages and executes skills (abilities) of the AI assistant
"""

from typing import Dict, Any, Type
from loguru import logger
from src.skills.base_skill import BaseSkill


class SkillManager:
    """Manages and executes skills"""

    def __init__(self):
        """Initialize the skill manager"""
        self.skills: Dict[str, BaseSkill] = {}
        logger.info("SkillManager initialized")

    def register_skill(self, intent: str, skill: BaseSkill) -> None:
        """
        Register a skill for handling an intent

        Args:
            intent (str): Intent name
            skill (BaseSkill): Skill instance
        """
        self.skills[intent] = skill
        logger.info(f"Skill registered for intent '{intent}': {skill.__class__.__name__}")

    def execute(self, intent: str, entities: Dict[str, Any]) -> str:
        """
        Execute the appropriate skill for the given intent

        Args:
            intent (str): Intent name
            entities (Dict): Extracted entities

        Returns:
            str: Response from skill execution
        """
        if intent not in self.skills:
            logger.warning(f"No skill registered for intent: {intent}")
            return f"I don't have a skill to handle '{intent}' yet."

        try:
            skill = self.skills[intent]
            response = skill.execute(entities)
            logger.info(f"Skill '{intent}' executed successfully")
            return response
        except Exception as e:
            logger.error(f"Error executing skill '{intent}': {str(e)}")
            return f"Error executing skill: {str(e)}"

    def get_skill(self, intent: str) -> BaseSkill:
        """
        Get a skill by intent name

        Args:
            intent (str): Intent name

        Returns:
            BaseSkill: Skill instance or None
        """
        return self.skills.get(intent)

    def get_registered_skills(self) -> Dict[str, str]:
        """
        Get information about all registered skills

        Returns:
            Dict: Skill information
        """
        return {
            intent: skill.__class__.__name__ for intent, skill in self.skills.items()
        }

    def list_skills(self) -> None:
        """List all registered skills"""
        if not self.skills:
            logger.info("No skills registered")
            return

        logger.info("Registered skills:")
        for intent, skill in self.skills.items():
            logger.info(f"  - {intent}: {skill.__class__.__name__}")
