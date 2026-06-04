"""
SLAOP: Universal Session Handoff & Context Lifecycle Manager

Properly end work sessions. Capture progress, save context, clear your mind,
and resume fresh — automatically.

Works with: Claude Code, VS Code, GitHub, CLI, and more.
"""

__version__ = "2.0.0"
__author__ = "Bram van den Elst"

from .session_interview import SessionInterview
from .context_monitor import ContextMonitor
from .safe_commit import SafeCommit
from .session_lifecycle import SessionLifecycle
from .project_wisdom import ProjectWisdom
from .transcript_analyzer import TranscriptAnalyzer

__all__ = [
    "SessionInterview",
    "ContextMonitor",
    "SafeCommit",
    "SessionLifecycle",
    "ProjectWisdom",
    "TranscriptAnalyzer",
]
