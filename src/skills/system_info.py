"""
System Info Skill
Provides information about system resources
"""

import psutil
from typing import Dict, Any
from .base_skill import BaseSkill


class SystemInfoSkill(BaseSkill):
    """Provides system information like CPU, memory, disk usage"""

    def __init__(self):
        """Initialize the system info skill"""
        super().__init__(
            name="System Info",
            description="Provides information about system resources",
        )

    def execute(self, entities: Dict[str, Any]) -> str:
        """
        Execute the system info skill

        Args:
            entities (Dict): Extracted entities (unused)

        Returns:
            str: System information
        """
        try:
            # Get system information
            cpu_percent = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage("/")

            system_info = f"""
📊 System Information:

💻 CPU Usage: {cpu_percent}%

🧠 Memory:
   - Used: {memory.percent}%
   - Available: {memory.available / (1024**3):.2f} GB
   - Total: {memory.total / (1024**3):.2f} GB

💾 Disk:
   - Used: {disk.percent}%
   - Free: {disk.free / (1024**3):.2f} GB
   - Total: {disk.total / (1024**3):.2f} GB
            """
            return system_info.strip()

        except Exception as e:
            return f"Error retrieving system information: {str(e)}"
