#!/usr/bin/env python3
"""
Context Monitor: Track context usage and auto-trigger /slaop

Monitors context % and suggests/auto-executes session handoff.
"""

import json
from pathlib import Path
from datetime import datetime
from typing import Optional, Dict

class ContextMonitor:
    """Monitor context usage and trigger slaop automatically."""

    # Thresholds for different actions
    SUGGEST_THRESHOLD = 50       # Suggest at 50%
    WARN_THRESHOLD = 70          # Strongly suggest at 70%
    AUTO_TRIGGER_THRESHOLD = 85  # Auto-execute at 85%

    def __init__(self, config_path: Optional[Path] = None):
        """Initialize context monitor with optional config."""
        self.config_path = config_path or Path.home() / ".slaop" / "config.yaml"
        self.config = self._load_config()
        self.thresholds = {
            "suggest": self.config.get("suggest_threshold", self.SUGGEST_THRESHOLD),
            "warn": self.config.get("warn_threshold", self.WARN_THRESHOLD),
            "auto": self.config.get("auto_threshold", self.AUTO_TRIGGER_THRESHOLD),
        }

    def _load_config(self) -> Dict:
        """Load config file if exists."""
        if self.config_path.exists():
            import yaml
            with open(self.config_path) as f:
                return yaml.safe_load(f) or {}
        return {}

    def check_context(self, context_percent: int) -> Dict:
        """
        Check context usage and return appropriate action.

        Args:
            context_percent: Current context usage (0-100)

        Returns:
            dict with:
              - action: "none" | "suggest" | "warn" | "auto_trigger"
              - message: User-facing message
              - confirm_timeout: Seconds to wait before auto-executing
        """

        if context_percent < self.thresholds["suggest"]:
            return {
                "action": "none",
                "message": None,
                "percent": context_percent
            }

        elif context_percent < self.thresholds["warn"]:
            return {
                "action": "suggest",
                "message": self._format_suggest(context_percent),
                "percent": context_percent,
                "buttons": ["Use /slaop", "Later", "Dismiss"]
            }

        elif context_percent < self.thresholds["auto"]:
            return {
                "action": "warn",
                "message": self._format_warn(context_percent),
                "percent": context_percent,
                "buttons": ["Run /slaop now", "In 5 min", "Skip"]
            }

        else:
            return {
                "action": "auto_trigger",
                "message": self._format_auto_trigger(context_percent),
                "percent": context_percent,
                "confirm_timeout": 5,
                "can_cancel": True
            }

    @staticmethod
    def _format_suggest(percent: int) -> str:
        """Format suggestion message."""
        return f"""
🔔 Context Monitor: {percent}% full

Your session is halfway full. Good time to wrap up?

/slaop would:
  ✓ Save what you did (10 questions)
  ✓ Commit progress (safe files only)
  ✓ Clear this clutter
  ✓ Resume fresh tomorrow with full context

[Use /slaop] [Later] [Dismiss]
""".strip()

    @staticmethod
    def _format_warn(percent: int) -> str:
        """Format warning message."""
        return f"""
⚠️  Context Monitor: {percent}% full

Session is getting bloated.

/slaop is recommended:
  ✓ Prevents context overflow
  ✓ Saves all session work
  ✓ Fresh start tomorrow
  ✓ Full context restored

[Run /slaop now] [In 5 min] [Skip]
""".strip()

    @staticmethod
    def _format_auto_trigger(percent: int) -> str:
        """Format auto-trigger message."""
        return f"""
🚨 Context Monitor: {percent}% full

Running /slaop automatically in 5 seconds...

[Cancel] [Run Now]

This will:
  ✓ Interview your session (10 questions)
  ✓ Save everything important
  ✓ Commit your work safely
  ✓ Clear context
  ✓ Restore project context automatically
""".strip()

    @staticmethod
    def save_check_history(project_path: Path):
        """Save when /slaop was last triggered."""
        history_file = project_path / ".slaop-history.json"

        history = {}
        if history_file.exists():
            with open(history_file) as f:
                history = json.load(f)

        history["last_slaop"] = datetime.now().isoformat()
        history["count"] = history.get("count", 0) + 1

        with open(history_file, "w") as f:
            json.dump(history, f, indent=2)

        return history


if __name__ == "__main__":
    monitor = ContextMonitor()

    # Test different levels
    for percent in [30, 50, 70, 85, 95]:
        result = monitor.check_context(percent)
        print(f"\n{percent}%: {result['action']}")
        if result.get("message"):
            print(result["message"])
