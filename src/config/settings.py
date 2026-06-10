"""
Settings Configuration
Manages configuration for TRON1
"""

import os
import yaml
from typing import Dict, Any
from loguru import logger


class Settings:
    """Configuration settings for TRON1"""

    def __init__(self, config_path: str = "config/config.yaml"):
        """
        Initialize settings

        Args:
            config_path (str): Path to configuration file
        """
        self.config_path = config_path
        self.config: Dict[str, Any] = {}
        self._load_config()
        logger.info("Settings initialized")

    def _load_config(self) -> None:
        """Load configuration from YAML file"""
        if os.path.exists(self.config_path):
            try:
                with open(self.config_path, "r", encoding="utf-8") as f:
                    self.config = yaml.safe_load(f) or {}
                logger.info(f"Configuration loaded from {self.config_path}")
            except Exception as e:
                logger.error(f"Error loading configuration: {str(e)}")
                self.config = self._get_default_config()
        else:
            logger.warning(f"Configuration file not found: {self.config_path}")
            self.config = self._get_default_config()

    def _get_default_config(self) -> Dict[str, Any]:
        """Get default configuration"""
        return {
            "assistant": {
                "name": "TRON1",
                "language": "en",
                "debug": False,
            },
            "features": {
                "voice_input": False,
                "voice_output": False,
                "smart_home": False,
            },
            "api": {
                "weather_api": None,
                "calendar_api": None,
            },
        }

    def get(self, key: str, default: Any = None) -> Any:
        """
        Get a configuration value

        Args:
            key (str): Configuration key (supports nested keys with dots)
            default (Any): Default value if key not found

        Returns:
            Any: Configuration value
        """
        keys = key.split(".")
        value = self.config

        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
            else:
                return default

            if value is None:
                return default

        return value if value is not None else default

    def set(self, key: str, value: Any) -> None:
        """
        Set a configuration value

        Args:
            key (str): Configuration key (supports nested keys with dots)
            value (Any): Value to set
        """
        keys = key.split(".")
        config = self.config

        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]

        config[keys[-1]] = value
        logger.debug(f"Configuration updated: {key} = {value}")

    def get_all(self) -> Dict[str, Any]:
        """
        Get all configuration

        Returns:
            Dict: Complete configuration
        """
        return self.config
