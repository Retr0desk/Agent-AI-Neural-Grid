# File: cardinal_framework/__init__.py
"""
Cardinal Neural Framework
Version: 1.0.4-PRO
Protocol: CEP-1.0 (Cognitive Execution Protocol)
Status: Mission-Critical Ready
"""
from .cardinal_core import get_cardinal_system
from .cardinal_config import DOMAIN_SETTINGS

__all__ = ["get_cardinal_system", "DOMAIN_SETTINGS"]