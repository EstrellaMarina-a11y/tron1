"""
Text Input Module
Handles text-based user input
"""

from loguru import logger


class TextInput:
    """Handles text-based input from users"""

    def __init__(self, prompt: str = "TRON1> "):
        """
        Initialize text input handler

        Args:
            prompt (str): Input prompt text
        """
        self.prompt = prompt
        logger.info("TextInput initialized")

    def get_input(self) -> str:
        """
        Get user input from terminal

        Returns:
            str: User input text
        """
        try:
            user_input = input(self.prompt).strip()
            if user_input:
                logger.debug(f"Received input: {user_input}")
            return user_input
        except EOFError:
            logger.info("EOF detected, returning empty string")
            return ""
        except KeyboardInterrupt:
            logger.info("Keyboard interrupt detected")
            return "exit"
