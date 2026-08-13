#!/usr/bin/env python3
"""
Hint Layer Generator

Generates progressive hint structures for escape room puzzles
following established hint system design principles.
"""

import json
import sys
from dataclasses import dataclass, field
from typing import List, Dict, Optional
from enum import Enum


class HintLevel(Enum):
    """Progressive hint levels."""
    NUDGE = "level_1_nudge"
    GUIDANCE = "level_2_guidance"
    DIRECTION = "level_3_direction"
    INTERVENTION = "level_4_intervention"


class HintType(Enum):
    """Types of hint delivery mechanisms."""
    ENVIRONMENTAL = "environmental"
    CHARACTER = "character"
    PHYSICAL_OBJECT = "physical_object"
    GAME_MASTER = "game_master"


@dataclass
class HintLayer:
    """Represents a single hint layer in the progression."""
    level: HintLevel
    content: str
    delivery_mechanism: HintType
    trigger_condition: str
    diegetic_integration: str = ""


@dataclass
class PuzzleHintStructure:
    """Complete hint structure for a single puzzle."""
    puzzle_name: str
    puzzle_type: str
    difficulty: float
    hint_layers: List[HintLayer] = field(default_factory=list)
    escalation_strategy: str = ""
    notes: str = ""


class HintLayerGenerator:
    """Generates progressive hint structures for puzzles."""

    def __init__(self):
        """Initialize the hint generator."""
        self.puzzle_type_templates = self._initialize_type_templates()

    def _initialize_type_templates(self) -> Dict[str, Dict[str, List[str]]]:
        """Initialize hint templates by puzzle type."""
        return {
            "lock_and_key": {
                "nudge": [
                    "The key is somewhere in this area",
                    "Have you checked objects that might hide something small?",
                    "Look for objects that seem out of place",
                ],
                "guidance": [
                    "Check under or inside objects in this area",
                    "The key is hidden in or under something nearby",
                    "Look for objects that can be moved or opened",
                ],
                "direction": [
                    "The key is under/in [specific object]",
                    "Check [specific location] carefully",
                ],
                "intervention": [
                    "The key is [exact location with specific instructions]",
                ]
            },
            "sequence": {
                "nudge": [
                    "There's a pattern in the order",
                    "Consider what the clues suggest about sequence",
                    "Look for chronological or logical ordering",
                ],
                "guidance": [
                    "The sequence follows [pattern type]",
                    "Consider [specific attribute] for ordering",
                    "Look at [specific elements] for order hints",
                ],
                "direction": [
                    "The order is [first few elements]",
                    "Use [rule] to determine the sequence",
                ],
                "intervention": [
                    "The complete sequence is [full solution]",
                ]
            },
            "pattern": {
                "nudge": [
                    "Look for what the elements have in common",
                    "There's a pattern connecting these elements",
                    "Focus on [attribute] rather than [other attribute]",
                ],
                "guidance": [
                    "The pattern involves [specific type of pattern]",
                    "Look at how [attribute] changes between elements",
                    "Consider [specific relationship]",
                ],
                "direction": [
                    "The pattern is [specific pattern description]",
                    "Apply [rule] to find the solution",
                ],
                "intervention": [
                    "The solution is [complete pattern/solution]",
                ]
            },
            "physical": {
                "nudge": [
                    "This requires physical manipulation",
                    "Try interacting with the objects",
                    "Consider how these objects might connect",
                ],
                "guidance": [
                    "Try [specific type of manipulation]",
                    "The objects respond to [specific action]",
                    "Look for physical connections between elements",
                ],
                "direction": [
                    "[Specific physical action required]",
                    "Apply [specific manipulation] to solve",
                ],
                "intervention": [
                    "Perform [exact physical action] to solve",
                ]
            },
            "meta": {
                "nudge": [
                    "Step back and look at the big picture",
                    "Consider how previous puzzles connect",
                    "Think about what you've learned so far",
                ],
                "guidance": [
                    "Look for patterns across multiple puzzles",
                    "Consider [specific type of connection]",
                    "Think about how [elements] relate",
                ],
                "direction": [
                    "The solution involves [specific connection]",
                    "Combine [specific elements] to solve",
                ],
                "intervention": [
                    "The meta solution is [complete explanation]",
                ]
            }
        }

    def generate_hint_structure(
        self,
        puzzle_name: str,
        puzzle_type: str,
        difficulty: float,
        theme_context: str = "",
        custom_hints: Optional[Dict[str, str]] = None
    ) -> PuzzleHintStructure:
        """
        Generate a complete hint structure for a puzzle.

        Args:
            puzzle_name: Name of the puzzle
            puzzle_type: Type of puzzle (lock_and_key, sequence, etc.)
            difficulty: Difficulty rating (1-10)
            theme_context: Thematic context for diegetic integration
            custom_hints: Optional custom hint content by level

        Returns:
            PuzzleHintStructure with progressive hints
        """
        hint_structure = PuzzleHintStructure(
            puzzle_name=puzzle_name,
            puzzle_type=puzzle_type,
            difficulty=difficulty
        )

        # Determine hint timing based on difficulty
        timing = self._calculate_timing(difficulty)

        # Generate hint layers
        templates = self.puzzle_type_templates.get(puzzle_type, self.puzzle_type_templates["lock_and_key"])

        # Level 1: Nudge
        nudge_content = custom_hints.get("nudge") if custom_hints else self._select_template(templates["nudge"])
        hint_structure.hint_layers.append(HintLayer(
            level=HintLevel.NUDGE,
            content=nudge_content,
            delivery_mechanism=self._select_delivery_mechanism(puzzle_type, 1),
            trigger_condition=f"Time: {timing['level_1']} min OR stuck behavior detected",
            diegetic_integration=self._generate_diegetic_integration(puzzle_type, 1, theme_context)
        ))

        # Level 2: Guidance
        guidance_content = custom_hints.get("guidance") if custom_hints else self._select_template(templates["guidance"])
        hint_structure.hint_layers.append(HintLayer(
            level=HintLevel.GUIDANCE,
            content=guidance_content,
            delivery_mechanism=self._select_delivery_mechanism(puzzle_type, 2),
            trigger_condition=f"Time: {timing['level_2']} min OR frustration behavior detected",
            diegetic_integration=self._generate_diegetic_integration(puzzle_type, 2, theme_context)
        ))

        # Level 3: Direction
        direction_content = custom_hints.get("direction") if custom_hints else self._select_template(templates["direction"])
        hint_structure.hint_layers.append(HintLayer(
            level=HintLevel.DIRECTION,
            content=direction_content,
            delivery_mechanism=self._select_delivery_mechanism(puzzle_type, 3),
            trigger_condition=f"Time: {timing['level_3']} min OR abandonment behavior detected",
            diegetic_integration=self._generate_diegetic_integration(puzzle_type, 3, theme_context)
        ))

        # Level 4: Intervention
        intervention_content = custom_hints.get("intervention") if custom_hints else self._select_template(templates["intervention"])
        hint_structure.hint_layers.append(HintLayer(
            level=HintLevel.INTERVENTION,
            content=intervention_content,
            delivery_mechanism=HintType.GAME_MASTER,
            trigger_condition=f"Time: {timing['level_4']} min OR critical situation OR explicit request",
            diegetic_integration=self._generate_diegetic_integration(puzzle_type, 4, theme_context)
        ))

        # Generate escalation strategy
        hint_structure.escalation_strategy = self._generate_escalation_strategy(difficulty)

        return hint_structure

    def _calculate_timing(self, difficulty: float) -> Dict[str, int]:
        """Calculate hint timing based on puzzle difficulty."""
        if difficulty <= 4.0:  # Easy
            return {
                "level_1": 3,
                "level_2": 7,
                "level_3": 12,
                "level_4": 20
            }
        elif difficulty <= 7.0:  # Medium
            return {
                "level_1": 5,
                "level_2": 10,
                "level_3": 15,
                "level_4": 20
            }
        else:  # Hard
            return {
                "level_1": 8,
                "level_2": 15,
                "level_3": 25,
                "level_4": 30
            }

    def _select_template(self, templates: List[str]) -> str:
        """Select a template from the list (can be enhanced with AI)."""
        # Simple selection - can be enhanced with context-aware selection
        return templates[0] if templates else "Generic hint - review required"

    def _select_delivery_mechanism(self, puzzle_type: str, level: int) -> HintType:
        """Select appropriate delivery mechanism based on puzzle type and level."""
        if level == 4:
            return HintType.GAME_MASTER

        # Can be enhanced with more sophisticated selection
        return HintType.ENVIRONMENTAL

    def _generate_diegetic_integration(
        self, puzzle_type: str, level: int, theme_context: str
    ) -> str:
        """Generate diegetic integration description."""
        if not theme_context:
            return "Standard delivery - integrate with room theme"

        integration_examples = {
            1: "Subtle environmental cue consistent with room theme",
            2: "Character or system provides gentle guidance within narrative",
            3: "Clear direction delivered through in-universe mechanism",
            4: "Direct intervention through appropriate character/system"
        }

        base = integration_examples.get(level, "")
        return f"{base}. Theme: {theme_context}"

    def _generate_escalation_strategy(self, difficulty: float) -> str:
        """Generate escalation strategy description."""
        if difficulty <= 4.0:
            return "Quick escalation for easier puzzles to prevent frustration"
        elif difficulty <= 7.0:
            return "Standard progression allowing for problem-solving time"
        else:
            return "Extended escalation for difficult puzzles, allowing more discovery time"


def load_puzzle_data(filepath: str) -> List[Dict]:
    """Load puzzle data from JSON file."""
    with open(filepath, 'r') as f:
        data = json.load(f)
    return data.get('puzzles', [])


def generate_all_hints(puzzles: List[Dict], theme_context: str = "") -> List[PuzzleHintStructure]:
    """Generate hint structures for all puzzles."""
    generator = HintLayerGenerator()
    hint_structures = []

    for puzzle_data in puzzles:
        structure = generator.generate_hint_structure(
            puzzle_name=puzzle_data['name'],
            puzzle_type=puzzle_data['type'],
            difficulty=puzzle_data['difficulty'],
            theme_context=theme_context,
            custom_hints=puzzle_data.get('custom_hints')
        )
        hint_structures.append(structure)

    return hint_structures


def output_hint_structures(structures: List[PuzzleHintStructure], output_format: str = "text"):
    """Output hint structures in specified format."""
    if output_format == "json":
        output_json(structures)
    else:
        output_text(structures)


def output_text(structures: List[PuzzleHintStructure]):
    """Output hint structures as formatted text."""
    print("=" * 80)
    print("PROGRESSIVE HINT STRUCTURES")
    print("=" * 80)
    print()

    for structure in structures:
        print(f"PUZZLE: {structure.puzzle_name}")
        print(f"Type: {structure.puzzle_type} | Difficulty: {structure.difficulty}/10")
        print(f"Escalation Strategy: {structure.escalation_strategy}")
        print("-" * 80)

        for layer in structure.hint_layers:
            print(f"\n{layer.level.value.upper().replace('_', ' ')}")
            print(f"  Content: {layer.content}")
            print(f"  Delivery: {layer.delivery_mechanism.value}")
            print(f"  Trigger: {layer.trigger_condition}")
            print(f"  Integration: {layer.diegetic_integration}")

        if structure.notes:
            print(f"\nNotes: {structure.notes}")

        print("\n" + "=" * 80 + "\n")


def output_json(structures: List[PuzzleHintStructure]):
    """Output hint structures as JSON."""
    output = []
    for structure in structures:
        structure_dict = {
            "puzzle_name": structure.puzzle_name,
            "puzzle_type": structure.puzzle_type,
            "difficulty": structure.difficulty,
            "escalation_strategy": structure.escalation_strategy,
            "notes": structure.notes,
            "hint_layers": [
                {
                    "level": layer.level.value,
                    "content": layer.content,
                    "delivery_mechanism": layer.delivery_mechanism.value,
                    "trigger_condition": layer.trigger_condition,
                    "diegetic_integration": layer.diegetic_integration
                }
                for layer in structure.hint_layers
            ]
        }
        output.append(structure_dict)

    print(json.dumps(output, indent=2))


def main():
    """Main entry point for script execution."""
    if len(sys.argv) < 2:
        print("Usage: python generate_hint_layers.py <puzzle_data.json> [--json]")
        print("\nExample puzzle_data.json format:")
        print(json.dumps({
            "puzzles": [
                {
                    "name": "Initial Lock",
                    "type": "lock_and_key",
                    "difficulty": 3.0,
                    "custom_hints": {
                        "nudge": "Custom nudge hint"
                    }
                }
            ],
            "theme_context": "Victorian mansion mystery"
        }, indent=2))
        sys.exit(1)

    filepath = sys.argv[1]
    output_format = "json" if "--json" in sys.argv else "text"

    with open(filepath, 'r') as f:
        data = json.load(f)

    puzzles = data.get('puzzles', [])
    theme_context = data.get('theme_context', '')

    structures = generate_all_hints(puzzles, theme_context)
    output_hint_structures(structures, output_format)


if __name__ == "__main__":
    main()
