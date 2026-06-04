#!/usr/bin/env python3
"""
Project Wisdom: Accumulate project knowledge over time

Capture patterns, gotchas, architecture decisions, and findings
that compound with each session.
"""

from pathlib import Path
from datetime import datetime
from typing import Optional, List, Dict

class ProjectWisdom:
    """Build and maintain project knowledge base."""

    WISDOM_FILE = "project-wisdom.md"

    def __init__(self, project_path: Path):
        """Initialize with project path."""
        self.project_path = Path(project_path)
        self.wisdom_file = self.project_path / self.WISDOM_FILE

    def load(self) -> Dict:
        """Load existing wisdom or create template."""
        if not self.wisdom_file.exists():
            return self._create_template()

        with open(self.wisdom_file) as f:
            content = f.read()

        return {"content": content, "exists": True}

    def _create_template(self) -> Dict:
        """Create new wisdom template."""
        template = """# Project Wisdom & Knowledge Base

**Project:** [Project name]
**Created:** {date}
**Last Updated:** {date}

---

## ✅ What Works Well

Patterns and approaches that are proven in this project:

- [Example: "React 19 + Vite for fast development builds"]
- [Example: "Firebase Firestore for real-time data"]

## ⚠️ Gotchas & Workarounds

Known issues, edge cases, and how to handle them:

- [Example: "Route params must be URI decoded (user had issues with special chars)"]
- [Example: "localStorage + PWA: must invalidate cache on updates"]

## 🏗️ Architecture Decisions

Why certain choices were made (helps next sessions understand context):

- [Example: "Why PWA? → Users on spotty boat WiFi, need offline access"]
- [Example: "Why Firebase? → Real-time race scores, no backend needed"]

## ⚡ Performance Lessons

Performance findings and optimizations:

- [Example: "Bundle size: watch out for node_modules bloat"]
- [Example: "Lazy load race details component to improve initial load"]

## 🧠 Common Mistakes to Avoid

Learned mistakes - things that were tried and didn't work:

- [Example: "Don't hardcode environment URLs (breaks in different envs)"]
- [Example: "Don't skip E2E tests before deploy (caught 3 bugs that way)"]

## 📚 Session History

Auto-populated with wisdom from each /slaop session.

---

*This knowledge base compounds with each session.
More sessions = more wisdom = better decisions.*
""".format(date=datetime.now().strftime("%Y-%m-%d"))

        return {"content": template, "exists": False}

    def add_from_session(self, session_recap: Dict) -> bool:
        """
        Add wisdom from session recap.

        Args:
            session_recap: Dict from SessionInterview with 10 Q answers

        Returns:
            True if added successfully
        """

        # Extract wisdom from session answers
        wisdom_entry = self._extract_wisdom(session_recap)

        if not wisdom_entry:
            return False

        # Append to wisdom file
        with open(self.wisdom_file, "a") as f:
            f.write(f"\n## Session Wisdom — {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n")
            f.write(wisdom_entry)

        return True

    @staticmethod
    def _extract_wisdom(recap: Dict) -> str:
        """Extract wisdom insights from session recap."""
        lines = []

        # From refactoring answer
        if recap.get("refactoring"):
            lines.append(f"**Pattern:** {recap['refactoring']}")

        # From blockers - these are gotchas
        if recap.get("blockers"):
            lines.append(f"**Gotcha:** {recap['blockers']}")

        # From tech debt - things to avoid
        if recap.get("tech_debt"):
            lines.append(f"**To Avoid:** {recap['tech_debt']}")

        # From what worked
        if recap.get("features"):
            lines.append(f"**What Worked:** {recap['features']}")

        return "\n\n".join(lines) if lines else ""

    def get_wisdom_context(self) -> str:
        """
        Get wisdom summary for loading at session start.

        Returns:
            Formatted wisdom context (short form for token efficiency)
        """

        if not self.wisdom_file.exists():
            return "No project wisdom yet.\n\nShare learnings with /slaop to build this."

        with open(self.wisdom_file) as f:
            content = f.read()

        # Extract key sections (not full history)
        sections = ["## ✅ What Works Well", "## ⚠️ Gotchas", "## 🧠 Common Mistakes"]

        wisdom = "## Project Wisdom (Auto-Loaded)\n\n"

        for section in sections:
            if section in content:
                start = content.find(section)
                # Find next section or end
                end = content.find("## ", start + 1)
                if end == -1:
                    end = len(content)

                excerpt = content[start:end].strip()
                wisdom += excerpt + "\n\n"

        return wisdom

    @staticmethod
    def prompt_wisdom_questions() -> Dict:
        """
        Additional questions for wisdom capture during session interview.

        Returns:
            Dict with Q11, Q12, Q13
        """

        return {
            "q11": {
                "question": "What gotchas or edge cases did you hit today?",
                "hint": "Document for next time so others (and you) avoid them",
                "section": "Gotchas"
            },
            "q12": {
                "question": "What pattern or approach worked really well?",
                "hint": "E.g., 'Component composition pattern', 'API caching strategy'",
                "section": "What Works Well"
            },
            "q13": {
                "question": "Any architecture insights or decisions made?",
                "hint": "Why choose X over Y? Why is this the right approach?",
                "section": "Architecture"
            }
        }


if __name__ == "__main__":
    # Test
    wisdom = ProjectWisdom(Path("."))
    template = wisdom.load()
    print(template["content"][:500])
