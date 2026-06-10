"""
Natural Language Understanding (NLU) Module
Processes user input and extracts intent and entities
"""

import re
from typing import Tuple, Dict, List, Any
from loguru import logger


class NLU:
    """Natural Language Understanding component"""

    def __init__(self):
        """Initialize the NLU module"""
        self.intents = {
            "weather": {
                "patterns": [
                    r"(clima|tiempo|weather)",
                    r"(¿)?cuál es el (clima|tiempo)",
                    r"(lloverá|lluvia|rain)",
                ],
                "entity_types": ["location"],
            },
            "system_info": {
                "patterns": [
                    r"(información|info|status)",
                    r"(cpu|memoria|disk|battery)",
                    r"(sistema|system)",
                ],
                "entity_types": [],
            },
            "calendar": {
                "patterns": [
                    r"(eventos|events|calendario|calendar)",
                    r"(cita|appointment|reunion|meeting)",
                    r"(¿)?qué (tengo|tenemos) (hoy|mañana)",
                ],
                "entity_types": ["date", "time"],
            },
            "smart_home": {
                "patterns": [
                    r"(enciende|apaga|turn on|turn off)",
                    r"(luz|luces|lights)",
                    r"(temperatura|heating|aire|air)",
                ],
                "entity_types": ["device", "state"],
            },
            "help": {
                "patterns": [
                    r"(ayuda|help|¿qué puedes hacer)",
                    r"(comandos|commands)",
                ],
                "entity_types": [],
            },
        }

        self.entities_patterns = {
            "location": r"(en|in) ([a-záéíóú]+)",
            "device": r"(luz|lamp|ventilador|fan|aire|ac|calefactor|heater)",
            "state": r"(encendido|on|apagado|off|abierto|open|cerrado|closed)",
            "time": r"(\d{1,2}:\d{2}|ahora|now|mañana|tomorrow|hoy|today)",
        }

        logger.info("NLU module initialized")

    def process(self, user_input: str) -> Tuple[str, Dict[str, Any]]:
        """
        Process user input and extract intent and entities

        Args:
            user_input (str): User's input text

        Returns:
            Tuple[str, Dict]: (intent, entities)
        """
        user_input = user_input.lower().strip()
        logger.debug(f"Processing input: {user_input}")

        # Detect intent
        intent = self._detect_intent(user_input)

        # Extract entities
        entities = self._extract_entities(user_input, intent)

        logger.info(f"Detected intent: {intent}, entities: {entities}")

        return intent, entities

    def _detect_intent(self, text: str) -> str:
        """
        Detect the intent from user input

        Args:
            text (str): Processed user input

        Returns:
            str: Detected intent name
        """
        for intent_name, intent_data in self.intents.items():
            for pattern in intent_data["patterns"]:
                if re.search(pattern, text, re.IGNORECASE):
                    logger.debug(f"Intent detected: {intent_name}")
                    return intent_name

        return "unknown"

    def _extract_entities(self, text: str, intent: str) -> Dict[str, Any]:
        """
        Extract entities from user input

        Args:
            text (str): Processed user input
            intent (str): Detected intent

        Returns:
            Dict: Extracted entities
        """
        entities = {}

        if intent in self.intents:
            required_entities = self.intents[intent]["entity_types"]

            for entity_type in required_entities:
                if entity_type in self.entities_patterns:
                    pattern = self.entities_patterns[entity_type]
                    match = re.search(pattern, text, re.IGNORECASE)

                    if match:
                        if entity_type == "location":
                            entities[entity_type] = match.group(2)
                        else:
                            entities[entity_type] = match.group(1)

        logger.debug(f"Extracted entities: {entities}")
        return entities

    def get_supported_intents(self) -> List[str]:
        """
        Get list of supported intents

        Returns:
            List[str]: List of supported intent names
        """
        return list(self.intents.keys())
