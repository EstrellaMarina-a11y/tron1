"""
Intent Handler Module
Routes intents to appropriate skills and manages execution
"""

from typing import Dict, Any, Callable
from loguru import logger


class IntentHandler:
    """Handles intent routing and execution"""

    def __init__(self):
        """Initialize the intent handler"""
        self.handlers: Dict[str, Callable] = {}
        self.default_handler = self._default_handler
        logger.info("IntentHandler initialized")

    def register_handler(self, intent: str, handler: Callable) -> None:
        """
        Register a handler for a specific intent

        Args:
            intent (str): Intent name
            handler (Callable): Handler function
        """
        self.handlers[intent] = handler
        logger.info(f"Handler registered for intent: {intent}")

    def handle(self, intent: str, entities: Dict[str, Any]) -> str:
        """
        Handle the detected intent

        Args:
            intent (str): Detected intent
            entities (Dict): Extracted entities

        Returns:
            str: Response from handler
        """
        handler = self.handlers.get(intent, self.default_handler)

        try:
            response = handler(entities)
            logger.info(f"Intent '{intent}' handled successfully")
            return response
        except Exception as e:
            logger.error(f"Error handling intent '{intent}': {str(e)}")
            return f"Sorry, I encountered an error while processing your request: {str(e)}"

    def _default_handler(self, entities: Dict[str, Any]) -> str:
        """
        Default handler for unknown intents

        Args:
            entities (Dict): Extracted entities

        Returns:
            str: Default response
        """
        return (
            "I'm sorry, I don't understand that command. "
            "You can ask me about weather, calendar, system information, or smart home control."
        )

    def get_registered_intents(self) -> list:
        """
        Get list of registered intents

        Returns:
            list: List of registered intent names
        """
        return list(self.handlers.keys())
