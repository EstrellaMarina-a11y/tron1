"""
Tests for Skills Module
"""

import pytest
from src.skills import HelpSkill, SystemInfoSkill


class TestHelpSkill:
    """Test cases for HelpSkill"""

    def test_help_skill_initialization(self):
        """Test HelpSkill initialization"""
        skill = HelpSkill()
        assert skill.name == "Help"
        assert skill.description is not None

    def test_help_skill_execution(self):
        """Test HelpSkill execution"""
        skill = HelpSkill()
        response = skill.execute({})
        assert response is not None
        assert len(response) > 0
        assert "Weather" in response


class TestSystemInfoSkill:
    """Test cases for SystemInfoSkill"""

    def test_system_info_skill_initialization(self):
        """Test SystemInfoSkill initialization"""
        skill = SystemInfoSkill()
        assert skill.name == "System Info"
        assert skill.description is not None

    def test_system_info_skill_execution(self):
        """Test SystemInfoSkill execution"""
        skill = SystemInfoSkill()
        response = skill.execute({})
        assert response is not None
        assert len(response) > 0
