"""
Base Skill Class
All skills inherit from this base class
"""

from abc import ABC, abstractmethod
from typing import Dict, Any
from loguru import logger


class BaseSkill(ABC):
    """Base class for all skills"""

    def __init__(self, name: str, description: str):
        """
        Initialize a skill

        Args:
            name (str): Skill name
            description (str): Skill description
        """
        self.name = name
        self.description = description
        logger.info(f"Skill '{name}' initialized")

    @abstractmethod
    def execute(self, entities: Dict[str, Any]) -> str:
        """
        Execute the skill

        Args:
            entities (Dict): Extracted entities from user input

        Returns:
            str: Response from skill execution
        """
        pass

    def __str__(self) -> str:
        """String representation of the skill"""
        return f"{self.name}: {self.description}"

    def __repr__(self) -> str:
        """Developer representation of the skill"""
        return f"<{self.__class__.__name__}(name='{self.name}')>"
