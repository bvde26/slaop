#!/usr/bin/env python3
"""
Transcript Analyzer: Auto-detect session patterns

Analyzes conversation history to extract:
- What features were worked on?
- What bugs were fixed?
- What refactoring happened?
- What blockers emerged?
"""

from typing import Optional, Dict, List
import re

class TranscriptAnalyzer:
    """Analyze transcript for session insights."""

    FEATURE_KEYWORDS = ["added", "built", "implemented", "created", "designed", "component"]
    BUG_KEYWORDS = ["fixed", "bug", "error", "issue", "broken", "not working"]
    REFACTOR_KEYWORDS = ["refactored", "cleaned", "optimized", "improved", "simplified"]
    BLOCKER_KEYWORDS = ["blocked", "waiting", "pending", "depends on", "can't", "unable"]

    def __init__(self, transcript: Optional[str] = None):
        """Initialize with optional transcript."""
        self.transcript = transcript or ""

    def analyze(self) -> Dict[str, List[str]]:
        """
        Analyze transcript and extract patterns.

        Returns:
            Dict with:
              - features: List of detected features
              - bugfixes: List of detected bug fixes
              - refactoring: List of detected refactoring
              - blockers: List of detected blockers
              - pattern: Overall session pattern
        """

        results = {
            "features": self._extract_features(),
            "bugfixes": self._extract_bugfixes(),
            "refactoring": self._extract_refactoring(),
            "blockers": self._extract_blockers(),
            "pattern": self._detect_pattern()
        }

        return results

    def _extract_features(self) -> List[str]:
        """Extract feature-related statements."""
        features = []

        for keyword in self.FEATURE_KEYWORDS:
            # Simple regex to find sentences with feature keywords
            pattern = rf"(?:^|\. )[^.]*\b{keyword}\b[^.]*\."
            matches = re.findall(pattern, self.transcript, re.IGNORECASE | re.MULTILINE)

            for match in matches:
                clean = match.strip(". ").strip()
                if clean and len(clean) > 10:  # Filter short matches
                    features.append(clean)

        return features[:3]  # Top 3

    def _extract_bugfixes(self) -> List[str]:
        """Extract bug fix related statements."""
        bugfixes = []

        for keyword in self.BUG_KEYWORDS:
            pattern = rf"(?:^|\. )[^.]*\b{keyword}\b[^.]*\."
            matches = re.findall(pattern, self.transcript, re.IGNORECASE | re.MULTILINE)

            for match in matches:
                clean = match.strip(". ").strip()
                if clean and len(clean) > 10:
                    bugfixes.append(clean)

        return bugfixes[:3]

    def _extract_refactoring(self) -> List[str]:
        """Extract refactoring related statements."""
        refactoring = []

        for keyword in self.REFACTOR_KEYWORDS:
            pattern = rf"(?:^|\. )[^.]*\b{keyword}\b[^.]*\."
            matches = re.findall(pattern, self.transcript, re.IGNORECASE | re.MULTILINE)

            for match in matches:
                clean = match.strip(". ").strip()
                if clean and len(clean) > 10:
                    refactoring.append(clean)

        return refactoring[:3]

    def _extract_blockers(self) -> List[str]:
        """Extract blocker statements."""
        blockers = []

        for keyword in self.BLOCKER_KEYWORDS:
            pattern = rf"(?:^|\. )[^.]*\b{keyword}\b[^.]*\."
            matches = re.findall(pattern, self.transcript, re.IGNORECASE | re.MULTILINE)

            for match in matches:
                clean = match.strip(". ").strip()
                if clean and len(clean) > 10:
                    blockers.append(clean)

        return blockers[:2]

    def _detect_pattern(self) -> str:
        """Detect overall session pattern."""
        feature_count = len(self._extract_features())
        bug_count = len(self._extract_bugfixes())
        refactor_count = len(self._extract_refactoring())

        if feature_count > bug_count and feature_count > refactor_count:
            return "Feature-heavy session (mostly new features built)"

        elif bug_count > feature_count and bug_count > refactor_count:
            return "Bug-fix focused (debugging and fixing issues)"

        elif refactor_count > feature_count and refactor_count > bug_count:
            return "Refactoring-focused (code cleanup and optimization)"

        else:
            return "Balanced work (features + bugs + refactoring)"

    def provide_hints(self) -> Dict[str, str]:
        """
        Provide pre-filled hints for interview questions.

        Returns:
            Dict mapping question numbers to pre-filled suggestions
        """

        analysis = self.analyze()

        hints = {}

        if analysis["features"]:
            hints["q1"] = f"Detected: {analysis['features'][0]}"

        if analysis["bugfixes"]:
            hints["q2"] = f"Detected: {analysis['bugfixes'][0]}"

        if analysis["refactoring"]:
            hints["q3"] = f"Detected: {analysis['refactoring'][0]}"

        if analysis["blockers"]:
            hints["q4"] = f"Detected: {analysis['blockers'][0]}"

        hints["pattern"] = analysis["pattern"]

        return hints


if __name__ == "__main__":
    # Test
    sample = """
    I added a new FAQ component to the homepage.
    Fixed a bug where route params weren't being decoded properly.
    Refactored the localStorage management code.
    Blocked on backend API changes from the ops team.
    """

    analyzer = TranscriptAnalyzer(sample)
    results = analyzer.analyze()
    print("Analysis:", results)
    print("\nHints:", analyzer.provide_hints())
