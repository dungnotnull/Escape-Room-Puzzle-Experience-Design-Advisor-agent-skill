#!/usr/bin/env python3
"""
Puzzle Sequence Analyzer

Analyzes puzzle sequences for pacing issues, flow-state problems,
and optimal progression patterns.
"""

import json
import sys
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Tuple
from enum import Enum


class PuzzleType(Enum):
    LOCK_AND_KEY = "lock_and_key"
    SEQUENCE = "sequence"
    PATTERN = "pattern"
    PHYSICAL = "physical"
    META = "meta"


@dataclass
class Puzzle:
    """Represents a single puzzle in the sequence."""
    name: str
    puzzle_type: PuzzleType
    difficulty: float  # 1-10 scale
    start_time: int  # minutes from room start
    expected_duration: int  # expected minutes to solve
    description: str = ""


@dataclass
class TimeWindow:
    """Represents a time window for challenge density analysis."""
    start_minute: int
    end_minute: int
    puzzles: List[Puzzle] = field(default_factory=list)

    @property
    def duration(self) -> int:
        return self.end_minute - self.start_minute

    def challenge_density(self) -> float:
        """Calculate challenge density for this window."""
        if not self.puzzles or self.duration == 0:
            return 0.0
        total_challenge = sum(p.difficulty for p in self.puzzles)
        return total_challenge / self.duration


@dataclass
class AnalysisResult:
    """Results from puzzle sequence analysis."""
    total_duration: int
    puzzle_count: int
    difficulty_curve: List[Tuple[int, float]]  # (time, avg_difficulty)
    challenge_densities: List[Tuple[str, float]]  # (window_label, density)
    issues: List[str] = field(default_factory=list)
    recommendations: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)


class PuzzleSequenceAnalyzer:
    """Analyzes puzzle sequences for pacing and flow issues."""

    def __init__(self, window_size: int = 15):
        """
        Initialize the analyzer.

        Args:
            window_size: Time window size for challenge density analysis (minutes)
        """
        self.window_size = window_size

    def analyze_sequence(self, puzzles: List[Puzzle]) -> AnalysisResult:
        """
        Analyze a complete puzzle sequence.

        Args:
            puzzles: List of puzzles in chronological order

        Returns:
            AnalysisResult with findings and recommendations
        """
        if not puzzles:
            return AnalysisResult(
                total_duration=0,
                puzzle_count=0,
                difficulty_curve=[],
                challenge_densities=[],
                issues=["No puzzles provided for analysis"],
                recommendations=["Add puzzles to create room experience"]
            )

        # Calculate total duration
        total_duration = max(p.start_time + p.expected_duration for p in puzzles)

        # Analyze difficulty curve
        difficulty_curve = self._analyze_difficulty_curve(puzzles, total_duration)

        # Analyze challenge densities
        challenge_densities = self._analyze_challenge_densities(puzzles, total_duration)

        # Identify issues
        issues = self._identify_issues(puzzles, difficulty_curve, challenge_densities)

        # Generate recommendations
        recommendations = self._generate_recommendations(issues, puzzles)

        # Generate warnings
        warnings = self._generate_warnings(puzzles, challenge_densities)

        return AnalysisResult(
            total_duration=total_duration,
            puzzle_count=len(puzzles),
            difficulty_curve=difficulty_curve,
            challenge_densities=challenge_densities,
            issues=issues,
            recommendations=recommendations,
            warnings=warnings
        )

    def _analyze_difficulty_curve(
        self, puzzles: List[Puzzle], total_duration: int
    ) -> List[Tuple[int, float]]:
        """Analyze difficulty progression over time."""
        curve_points = []
        time_points = list(range(0, total_duration + 1, 5))  # Every 5 minutes

        for time_point in time_points:
            active_puzzles = [
                p for p in puzzles
                if p.start_time <= time_point < p.start_time + p.expected_duration
            ]
            if active_puzzles:
                avg_difficulty = sum(p.difficulty for p in active_puzzles) / len(active_puzzles)
            else:
                avg_difficulty = 0.0
            curve_points.append((time_point, avg_difficulty))

        return curve_points

    def _analyze_challenge_densities(
        self, puzzles: List[Puzzle], total_duration: int
    ) -> List[Tuple[str, float]]:
        """Analyze challenge density across time windows."""
        windows = []
        window_start = 0

        while window_start < total_duration:
            window_end = min(window_start + self.window_size, total_duration)
            window = TimeWindow(window_start, window_end)

            # Find puzzles active in this window
            for puzzle in puzzles:
                puzzle_end = puzzle.start_time + puzzle.expected_duration
                if not (puzzle_end <= window_start or puzzle.start_time >= window_end):
                    # Puzzle overlaps with this window
                    window.puzzles.append(puzzle)

            density = window.challenge_density()
            window_label = f"{window_start}-{window_end} min"
            windows.append((window_label, density))

            window_start = window_end

        return windows

    def _identify_issues(
        self, puzzles: List[Puzzle], difficulty_curve: List[Tuple[int, float]],
        challenge_densities: List[Tuple[str, float]]
    ) -> List[str]:
        """Identify pacing and flow issues."""
        issues = []

        # Check for frustration walls
        for time_point, difficulty in difficulty_curve:
            if difficulty > 8.0:
                issues.append(
                    f"Frustration wall at {time_point} minutes: "
                    f"difficulty {difficulty:.1f}/10"
                )

        # Check for boring lulls
        for time_point, difficulty in difficulty_curve:
            if difficulty < 3.0 and time_point > 10:  # Allow early warm-up
                issues.append(
                    f"Boring lull at {time_point} minutes: "
                    f"difficulty {difficulty:.1f}/10"
                )

        # Check challenge density issues
        for window_label, density in challenge_densities:
            if density > 8.0:
                issues.append(
                    f"High challenge density in {window_label}: {density:.1f} "
                    f"(frustration risk)"
                )
            elif density < 4.0:
                issues.append(
                    f"Low challenge density in {window_label}: {density:.1f} "
                    f"(boring risk)"
                )

        # Check for puzzle type variety
        type_counts = {}
        for puzzle in puzzles:
            type_counts[puzzle.puzzle_type] = type_counts.get(puzzle.puzzle_type, 0) + 1

        if len(type_counts) < 3 and len(puzzles) > 5:
            issues.append(
                f"Limited puzzle type variety: {len(type_counts)} types for {len(puzzles)} puzzles"
            )

        return issues

    def _generate_recommendations(
        self, issues: List[str], puzzles: List[Puzzle]
    ) -> List[str]:
        """Generate specific recommendations based on issues."""
        recommendations = []

        # Check if issues exist
        if not issues:
            recommendations.append("Puzzle sequence appears well-balanced")
            return recommendations

        # Analyze issues and generate recommendations
        has_frustration = any("frustration" in issue.lower() for issue in issues)
        has_boredom = any("boring" in issue.lower() or "low challenge" in issue.lower() for issue in issues)

        if has_frustration:
            recommendations.append(
                "Add simpler puzzle(s) before difficult ones to smooth difficulty curve"
            )
            recommendations.append(
                "Insert recovery periods between high-difficulty puzzles"
            )
            recommendations.append(
                "Consider splitting complex puzzles into multiple simpler steps"
            )

        if has_boredom:
            recommendations.append(
                "Increase puzzle complexity in low-challenge areas"
            )
            recommendations.append(
                "Add parallel constraints to existing puzzles"
            )
            recommendations.append(
                "Consider adding engagement elements (narrative reveals, etc.)"
            )

        # Check for type variety
        type_counts = {}
        for puzzle in puzzles:
            type_counts[puzzle.puzzle_type] = type_counts.get(puzzle.puzzle_type, 0) + 1

        dominant_type = max(type_counts, key=type_counts.get) if type_counts else None
        if dominant_type and type_counts[dominant_type] > len(puzzles) * 0.6:
            recommendations.append(
                f"Reduce reliance on {dominant_type.value} puzzles; "
                f"add more variety"
            )

        return recommendations

    def _generate_warnings(
        self, puzzles: List[Puzzle], challenge_densities: List[Tuple[str, float]]
    ) -> List[str]:
        """Generate warnings for potential problems."""
        warnings = []

        # Check for very high individual puzzles
        for puzzle in puzzles:
            if puzzle.difficulty > 9.0:
                warnings.append(
                    f"Very high difficulty puzzle '{puzzle.name}' ({puzzle.difficulty}/10) "
                    f"may create significant bottleneck"
                )

        # Check for density variation
        densities = [density for _, density in challenge_densities]
        if densities:
            max_density = max(densities)
            min_density = min(densities)
            variation = max_density - min_density

            if variation > 5.0:
                warnings.append(
                    f"Large challenge density variation ({variation:.1f}) "
                    f"may create pacing jerkiness"
                )

        # Check for puzzle clustering
        if len(puzzles) > 1:
            time_gaps = []
            sorted_puzzles = sorted(puzzles, key=lambda p: p.start_time)
            for i in range(1, len(sorted_puzzles)):
                gap = sorted_puzzles[i].start_time - (
                    sorted_puzzles[i-1].start_time + sorted_puzzles[i-1].expected_duration
                )
                time_gaps.append(gap)

            if time_gaps and max(time_gaps) > 10:
                warnings.append(
                    f"Large time gap ({max(time_gaps)} minutes) between puzzles "
                    f"may create boring period"
                )

        return warnings


def load_puzzles_from_file(filepath: str) -> List[Puzzle]:
    """Load puzzles from JSON file."""
    with open(filepath, 'r') as f:
        data = json.load(f)

    puzzles = []
    for puzzle_data in data.get('puzzles', []):
        puzzles.append(Puzzle(
            name=puzzle_data['name'],
            puzzle_type=PuzzleType(puzzle_data['type']),
            difficulty=puzzle_data['difficulty'],
            start_time=puzzle_data['start_time'],
            expected_duration=puzzle_data['expected_duration'],
            description=puzzle_data.get('description', '')
        ))

    return puzzles


def main():
    """Main entry point for script execution."""
    if len(sys.argv) < 2:
        print("Usage: python analyze_puzzle_sequence.py <puzzle_data.json>")
        print("\nExample puzzle_data.json format:")
        print(json.dumps({
            "puzzles": [
                {
                    "name": "Initial Lock",
                    "type": "lock_and_key",
                    "difficulty": 3.0,
                    "start_time": 0,
                    "expected_duration": 8,
                    "description": "Simple warm-up puzzle"
                }
            ]
        }, indent=2))
        sys.exit(1)

    filepath = sys.argv[1]
    puzzles = load_puzzles_from_file(filepath)

    analyzer = PuzzleSequenceAnalyzer(window_size=15)
    result = analyzer.analyze_sequence(puzzles)

    # Print results
    print("=== PUZZLE SEQUENCE ANALYSIS ===\n")
    print(f"Total Duration: {result.total_duration} minutes")
    print(f"Puzzle Count: {result.puzzle_count}\n")

    print("DIFFICULTY CURVE:")
    for time_point, difficulty in result.difficulty_curve:
        print(f"  {time_point:3d} min: {difficulty:5.1f}/10")

    print("\nCHALLENGE DENSITY:")
    for window_label, density in result.challenge_densities:
        status = "OK" if 4.0 <= density <= 8.0 else "WARNING"
        print(f"  {window_label}: {density:5.1f} [{status}]")

    if result.warnings:
        print("\nWARNINGS:")
        for warning in result.warnings:
            print(f"  ⚠️  {warning}")

    if result.issues:
        print("\nISSUES IDENTIFIED:")
        for issue in result.issues:
            print(f"  • {issue}")

    if result.recommendations:
        print("\nRECOMMENDATIONS:")
        for recommendation in result.recommendations:
            print(f"  → {recommendation}")


if __name__ == "__main__":
    main()
