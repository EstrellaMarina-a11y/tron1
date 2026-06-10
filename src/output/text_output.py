"""
Text Output Module
Handles text-based response output
"""

from loguru import logger


class TextOutput:
    """Handles text-based output to users"""

    def __init__(self):
        """Initialize text output handler"""
        logger.info("TextOutput initialized")

    def display(self, message: str) -> None:
        """
        Display a message to the user

        Args:
            message (str): Message to display
        """
        if message:
            print(f"\n🤖 TRON1: {message}\n")
            logger.debug(f"Output displayed: {message}")

    def display_error(self, error: str) -> None:
        """
        Display an error message

        Args:
            error (str): Error message
        """
        print(f"\n❌ TRON1 Error: {error}\n")
        logger.error(f"Error displayed: {error}")

    def display_welcome(self) -> None:
        """Display welcome message"""
        welcome = """
╔════════════════════════════════════���═══╗
║      Welcome to TRON1 AI Assistant     ║
║  Similar to Jarvis and Hermes Systems  ║
╚════════════════════════════════════════╝

Type 'help' for available commands
Type 'exit' or 'quit' to close the assistant

Ready to assist you! 🚀
        """
        print(welcome)

    def display_goodbye(self) -> None:
        """Display goodbye message"""
        goodbye = """
╔════════════════════════════════════════╗
║           Goodbye from TRON1!          ║
║     Thank you for using the system     ║
╚════════════════════════════════════════╝
        """
        print(goodbye)
