#!/usr/bin/env python3
"""
Accessibility Validator

Validates escape room puzzle designs against accessibility framework
requirements to ensure inclusive design.
"""

import json
import sys
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Set
from enum import Enum


class AbilityDimension(Enum):
    """Dimensions of ability to check."""
    PHYSICAL = "physical"
    VISUAL = "visual"
    AUDITORY = "auditory"
    COGNITIVE = "cognitive"
    NEURODIVERSITY = "neurodiversity"
    AGE_EXPERIENCE = "age_experience"


class Severity(Enum):
    """Severity levels for accessibility issues."""
    CRITICAL = "critical"  # Excludes players completely
    HIGH = "high"  # Significant barrier
    MEDIUM = "medium"  # Moderate barrier
    LOW = "low"  # Minor barrier
    INFO = "info"  # Suggestion for improvement


@dataclass
class AccessibilityIssue:
    """Represents an accessibility issue found during validation."""
    dimension: AbilityDimension
    severity: Severity
    description: str
    location: str  # Which puzzle/element this affects
    recommendation: str
    wcag_reference: Optional[str] = None


@dataclass
class ValidationResult:
    """Results from accessibility validation."""
    total_issues: int
    issues_by_severity: Dict[Severity, int]
    issues_by_dimension: Dict[AbilityDimension, List[AccessibilityIssue]]
    critical_issues: List[AccessibilityIssue]
    accessibility_score: float  # 0-100 scale
    recommendations: List[str] = field(default_factory=list)
    passed_checks: List[str] = field(default_factory=list)


class AccessibilityValidator:
    """Validates puzzle designs against accessibility requirements."""

    def __init__(self):
        """Initialize the validator with accessibility rules."""
        self.rules = self._initialize_rules()

    def _initialize_rules(self) -> Dict[AbilityDimension, List[Dict]]:
        """Initialize accessibility validation rules."""
        return {
            AbilityDimension.PHYSICAL: [
                {
                    "check": "wheelchair_accessible",
                    "description": "All puzzle elements reachable from wheelchair height (18-48\")",
                    "severity": Severity.CRITICAL,
                    "recommendation": "Place essential elements within reach range or provide alternative approaches"
                },
                {
                    "check": "no_crawling_required",
                    "description": "No essential crawling or climbing required",
                    "severity": Severity.HIGH,
                    "recommendation": "Design alternatives or provide tools for reaching high/low elements"
                },
                {
                    "check": "one_handed_operation",
                    "description": "Puzzle can be solved with one hand",
                    "severity": Severity.MEDIUM,
                    "recommendation": "Ensure actions don't require simultaneous use of both hands"
                },
                {
                    "check": "reasonable_object_weight",
                    "description": "Objects weigh less than 15 lbs",
                    "severity": Severity.MEDIUM,
                    "recommendation": "Provide lightweight versions or alternative approaches"
                },
                {
                    "check": "no_fine_motor_required",
                    "description": "No essential fine motor skills required",
                    "severity": Severity.HIGH,
                    "recommendation": "Provide larger grip alternatives or tool-based solutions"
                }
            ],
            AbilityDimension.VISUAL: [
                {
                    "check": "color_not_primary",
                    "description": "Color is not the only way information is conveyed",
                    "severity": Severity.HIGH,
                    "recommendation": "Add symbols, shapes, or textures alongside colors",
                    "wcag_reference": "WCAG 2.1 1.4.1"
                },
                {
                    "check": "sufficient_contrast",
                    "description": "High contrast for essential information (4.5:1 minimum)",
                    "severity": Severity.HIGH,
                    "recommendation": "Use high-contrast color combinations",
                    "wcag_reference": "WCAG 2.1 1.4.3"
                },
                {
                    "check": "large_enough_text",
                    "description": "Text is 12pt minimum, 18pt preferred",
                    "severity": Severity.MEDIUM,
                    "recommendation": "Increase text size or provide magnification tools",
                    "wcag_reference": "WCAG 2.1 1.4.4"
                },
                {
                    "check": "no_strobe_effects",
                    "description": "No flashing/strobe effects without warning",
                    "severity": Severity.CRITICAL,
                    "recommendation": "Remove effects or provide clear warnings",
                    "wcag_reference": "WCAG 2.1 2.3.1"
                },
                {
                    "check": "visual_alternatives_to_audio",
                    "description": "Visual alternatives provided for audio cues",
                    "severity": Severity.HIGH,
                    "recommendation": "Add visual indicators for audio information",
                    "wcag_reference": "WCAG 2.1 1.2.3"
                }
            ],
            AbilityDimension.AUDITORY: [
                {
                    "check": "visual_alternatives_to_sound",
                    "description": "Visual alternatives for audio cues",
                    "severity": Severity.HIGH,
                    "recommendation": "Provide text, lights, or visual indicators for audio information"
                },
                {
                    "check": "written_transcripts",
                    "description": "Written transcripts for spoken information",
                    "severity": Severity.MEDIUM,
                    "recommendation": "Provide written versions of any audio content"
                },
                {
                    "check": "completion_without_hearing",
                    "description": "Game can be completed without hearing",
                    "severity": Severity.CRITICAL,
                    "recommendation": "Ensure no essential information is audio-only"
                },
                {
                    "check": "adjustable_volume",
                    "description": "Volume levels adjustable or reasonable",
                    "severity": Severity.LOW,
                    "recommendation": "Provide volume controls or ensure reasonable default levels"
                }
            ],
            AbilityDimension.COGNITIVE: [
                {
                    "check": "clear_instructions",
                    "description": "Instructions are clear and explicit",
                    "severity": Severity.HIGH,
                    "recommendation": "Simplify language and provide step-by-step guidance"
                },
                {
                    "check": "no_time_pressure_for_comprehension",
                    "description": "No essential time pressure for comprehension",
                    "severity": Severity.MEDIUM,
                    "recommendation": "Provide extended time or pause options for comprehension"
                },
                {
                    "check": "information_reference_during_solving",
                    "description": "Information can be referenced during solving",
                    "severity": Severity.MEDIUM,
                    "recommendation": "Allow players to reference clues/information during puzzle"
                },
                {
                    "check": "no_essential_memory_load",
                    "description": "No essential memorization of long sequences",
                    "severity": Severity.MEDIUM,
                    "recommendation": "Provide memory aids or allow note-taking"
                },
                {
                    "check": "progress_indicators",
                    "description": "Progress through puzzle is clear",
                    "severity": Severity.LOW,
                    "recommendation": "Add progress indicators for multi-step puzzles"
                }
            ],
            AbilityDimension.NEURODIVERSITY: [
                {
                    "check": "social_interaction_optional",
                    "description": "Social interaction not strictly required",
                    "severity": Severity.MEDIUM,
                    "recommendation": "Design individual puzzle paths or make collaboration optional"
                },
                {
                    "check": "sensory_overload_points_avoidable",
                    "description": "Sensory overload points can be avoided",
                    "severity": Severity.MEDIUM,
                    "recommendation": "Design quiet zones or allow bypass of intense sensory elements"
                },
                {
                    "check": "clear_expectations",
                    "description": "Expectations and rules are explicit",
                    "severity": Severity.LOW,
                    "recommendation": "Make all requirements and expectations clear upfront"
                },
                {
                    "check": "quiet_spaces_available",
                    "description": "Quiet/low-stimulation spaces available",
                    "severity": Severity.INFO,
                    "recommendation": "Design areas where players can reduce sensory input"
                }
            ],
            AbilityDimension.AGE_EXPERIENCE: [
                {
                    "check": "age_appropriate_content",
                    "description": "Content and themes are age-appropriate",
                    "severity": Severity.HIGH,
                    "recommendation": "Review content for target age groups"
                },
                {
                    "check": "no_lifecycle_knowledge_required",
                    "description": "No specific life experience required",
                    "severity": Severity.MEDIUM,
                    "recommendation": "Ensure puzzles don't require specific cultural knowledge"
                },
                {
                    "check": "intuitive_controls",
                    "description": "Controls and interactions are intuitive",
                    "severity": Severity.LOW,
                    "recommendation": "Use familiar interaction patterns and clear labels"
                }
            ]
        }

    def validate_puzzle(self, puzzle_data: Dict) -> ValidationResult:
        """
        Validate a single puzzle against accessibility requirements.

        Args:
            puzzle_data: Dictionary containing puzzle information

        Returns:
            ValidationResult with all findings
        """
        issues = []
        passed_checks = []

        # Check all dimensions
        for dimension, rules in self.rules.items():
            for rule in rules:
                check_name = rule["check"]
                # Assume puzzle passes unless explicitly failed
                passes = puzzle_data.get("accessibility_checks", {}).get(check_name, True)

                if not passes:
                    issue = AccessibilityIssue(
                        dimension=dimension,
                        severity=rule["severity"],
                        description=rule["description"],
                        location=puzzle_data.get("name", "Unknown puzzle"),
                        recommendation=rule["recommendation"],
                        wcag_reference=rule.get("wcag_reference")
                    )
                    issues.append(issue)
                else:
                    passed_checks.append(f"{dimension.value}: {rule['description']}")

        # Organize issues
        issues_by_dimension = {}
        for issue in issues:
            if issue.dimension not in issues_by_dimension:
                issues_by_dimension[issue.dimension] = []
            issues_by_dimension[issue.dimension].append(issue)

        # Count by severity
        issues_by_severity = {}
        for issue in issues:
            issues_by_severity[issue.severity] = issues_by_severity.get(issue.severity, 0) + 1

        # Separate critical issues
        critical_issues = [i for i in issues if i.severity == Severity.CRITICAL]

        # Calculate accessibility score
        accessibility_score = self._calculate_score(issues, len(self.rules))

        # Generate recommendations
        recommendations = self._generate_recommendations(issues_by_dimension)

        return ValidationResult(
            total_issues=len(issues),
            issues_by_severity=issues_by_severity,
            issues_by_dimension=issues_by_dimension,
            critical_issues=critical_issues,
            accessibility_score=accessibility_score,
            recommendations=recommendations,
            passed_checks=passed_checks
        )

    def _calculate_score(self, issues: List[AccessibilityIssue], total_rules: int) -> float:
        """Calculate accessibility score (0-100)."""
        if total_rules == 0:
            return 100.0

        # Weight issues by severity
        severity_weights = {
            Severity.CRITICAL: 20,
            Severity.HIGH: 10,
            Severity.MEDIUM: 5,
            Severity.LOW: 2,
            Severity.INFO: 0
        }

        total_penalty = sum(severity_weights.get(issue.severity, 0) for issue in issues)
        max_penalty = sum(severity_weights[s] for s in severity_weights) * total_rules

        if max_penalty == 0:
            return 100.0

        score = max(0, 100 - (total_penalty / max_penalty * 100))
        return round(score, 1)

    def _generate_recommendations(
        self, issues_by_dimension: Dict[AbilityDimension, List[AccessibilityIssue]]
    ) -> List[str]:
        """Generate recommendations based on issues found."""
        recommendations = []

        for dimension, issues in issues_by_dimension.items():
            if not issues:
                continue

            dimension_recommendations = []
            for issue in issues:
                if issue.recommendation not in dimension_recommendations:
                    dimension_recommendations.append(issue.recommendation)

            if dimension_recommendations:
                recommendations.append(
                    f"{dimension.value.replace('_', ' ').title()}: "
                    f"; ".join(dimension_recommendations[:2])  # Top 2 per dimension
                )

        return recommendations


def load_puzzle_data(filepath: str) -> List[Dict]:
    """Load puzzle data from JSON file."""
    with open(filepath, 'r') as f:
        data = json.load(f)
    return data.get('puzzles', [])


def validate_all_puzzles(puzzles: List[Dict]) -> List[ValidationResult]:
    """Validate all puzzles and return results."""
    validator = AccessibilityValidator()
    results = []

    for puzzle in puzzles:
        result = validator.validate_puzzle(puzzle)
        results.append(result)

    return results


def output_validation_results(results: List[ValidationResult], output_format: str = "text"):
    """Output validation results in specified format."""
    if output_format == "json":
        output_json(results)
    else:
        output_text(results)


def output_text(results: List[ValidationResult]):
    """Output validation results as formatted text."""
    print("=" * 80)
    print("ACCESSIBILITY VALIDATION RESULTS")
    print("=" * 80)
    print()

    for i, result in enumerate(results, 1):
        print(f"PUZZLE {i}: {result.total_issues} issues found | Score: {result.accessibility_score}/100")
        print("-" * 80)

        if result.critical_issues:
            print("\n🚨 CRITICAL ISSUES:")
            for issue in result.critical_issues:
                print(f"  • [{issue.dimension.value.upper()}] {issue.description}")
                print(f"    Recommendation: {issue.recommendation}")

        # Show issues by dimension
        for dimension, issues in result.issues_by_dimension.items():
            if issues and all(i.severity != Severity.CRITICAL for i in issues):
                print(f"\n{dimension.value.replace('_', ' ').title()}:")
                for issue in issues:
                    emoji = "⚠️" if issue.severity in [Severity.HIGH, Severity.MEDIUM] else "ℹ️"
                    print(f"  {emoji} [{issue.severity.value.upper()}] {issue.description}")

        if result.recommendations:
            print("\n📋 RECOMMENDATIONS:")
            for rec in result.recommendations:
                print(f"  → {rec}")

        print("\n" + "=" * 80 + "\n")

    # Summary
    total_issues = sum(r.total_issues for r in results)
    avg_score = sum(r.accessibility_score for r in results) / len(results) if results else 0
    total_critical = sum(len(r.critical_issues) for r in results)

    print(f"SUMMARY: {total_issues} total issues | {total_critical} critical | Avg score: {avg_score:.1f}/100")


def output_json(results: List[ValidationResult]):
    """Output validation results as JSON."""
    output = []
    for result in results:
        result_dict = {
            "total_issues": result.total_issues,
            "accessibility_score": result.accessibility_score,
            "issues_by_severity": {
                sev.value: count for sev, count in result.issues_by_severity.items()
            },
            "critical_issues": [
                {
                    "dimension": issue.dimension.value,
                    "severity": issue.severity.value,
                    "description": issue.description,
                    "location": issue.location,
                    "recommendation": issue.recommendation,
                    "wcag_reference": issue.wcag_reference
                }
                for issue in result.critical_issues
            ],
            "recommendations": result.recommendations,
            "passed_checks": result.passed_checks
        }
        output.append(result_dict)

    print(json.dumps(output, indent=2))


def main():
    """Main entry point for script execution."""
    if len(sys.argv) < 2:
        print("Usage: python validate_accessibility.py <puzzle_data.json> [--json]")
        print("\nExample puzzle_data.json format:")
        print(json.dumps({
            "puzzles": [
                {
                    "name": "Color Combination Lock",
                    "type": "pattern",
                    "difficulty": 5.0,
                    "accessibility_checks": {
                        "color_not_primary": False,
                        "sufficient_contrast": True,
                        "wheelchair_accessible": True
                    }
                }
            ]
        }, indent=2))
        sys.exit(1)

    filepath = sys.argv[1]
    output_format = "json" if "--json" in sys.argv else "text"

    puzzles = load_puzzle_data(filepath)
    results = validate_all_puzzles(puzzles)
    output_validation_results(results, output_format)


if __name__ == "__main__":
    main()
