"""
Tests for NLU Module
"""

import pytest
from src.core.nlu import NLU


@pytest.fixture
def nlu():
    """Create NLU instance for testing"""
    return NLU()


class TestNLU:
    """Test cases for NLU module"""

    def test_nlu_initialization(self, nlu):
        """Test NLU initialization"""
        assert nlu is not None
        assert len(nlu.intents) > 0

    def test_detect_weather_intent(self, nlu):
        """Test weather intent detection"""
        intent, _ = nlu.process("What's the weather?")
        assert intent == "weather"

    def test_detect_help_intent(self, nlu):
        """Test help intent detection"""
        intent, _ = nlu.process("help")
        assert intent == "help"

    def test_detect_system_info_intent(self, nlu):
        """Test system info intent detection"""
        intent, _ = nlu.process("Check system status")
        assert intent == "system_info"

    def test_unknown_intent(self, nlu):
        """Test unknown intent detection"""
        intent, _ = nlu.process("xyz abc 123")
        assert intent == "unknown"

    def test_extract_location_entity(self, nlu):
        """Test location entity extraction"""
        _, entities = nlu.process("What's the weather in Madrid?")
        assert "location" in entities
        assert entities["location"] == "madrid"

    def test_supported_intents(self, nlu):
        """Test getting supported intents"""
        intents = nlu.get_supported_intents()
        assert "weather" in intents
        assert "help" in intents
        assert "system_info" in intents
