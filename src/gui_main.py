"""
Main entry point for TRON1 GUI Application
"""

import sys
import os
from loguru import logger
from PyQt5.QtWidgets import QApplication

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.gui.main_window import MainWindow


def configure_logging():
    """Configure logging for GUI"""
    os.makedirs("logs", exist_ok=True)

    logger.remove()
    logger.add(
        "logs/tron1_gui.log",
        rotation="500 MB",
        retention="7 days",
        level="INFO",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
    )
    logger.add(
        sys.stderr,
        level="DEBUG",
        format="{time:HH:mm:ss} | {level: <8} | {message}",
    )


def main():
    """Main entry point for GUI application"""
    configure_logging()
    logger.info("Starting TRON1 GUI Application")

    app = QApplication(sys.argv)
    app.setApplicationName("TRON1 AI Assistant")
    app.setApplicationVersion("0.1.0")

    window = MainWindow()
    window.show()

    logger.info("TRON1 GUI window displayed")

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
