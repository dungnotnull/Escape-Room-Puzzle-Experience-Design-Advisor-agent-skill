# Asset Schemas and Definitions

Complete schema definitions for all structured data formats used in the escape room puzzle design advisor skill.

## Puzzle Schema

```json
{
  "type": "object",
  "description": "Represents a single puzzle in an escape room",
  "required": ["name", "type", "difficulty", "start_time", "expected_duration"],
  "properties": {
    "name": {
      "type": "string",
      "description": "Human-readable puzzle name"
    },
    "type": {
      "type": "string",
      "enum": ["lock_and_key", "sequence", "pattern_recognition", "physical_mechanical", "meta_puzzle"],
      "description": "Primary puzzle type from taxonomy"
    },
    "difficulty": {
      "type": "number",
      "minimum": 1.0,
      "maximum": 10.0,
      "description": "Difficulty rating on 1-10 scale"
    },
    "start_time": {
      "type": "integer",
      "minimum": 0,
      "description": "Expected start time in minutes from room beginning"
    },
    "expected_duration": {
      "type": "integer",
      "minimum": 1,
      "description": "Expected solve duration in minutes"
    },
    "description": {
      "type": "string",
      "description": "Detailed puzzle description"
    },
    "hybrid_elements": {
      "type": "array",
      "items": {
        "type": "string",
        "enum": ["lock_and_key", "sequence", "pattern_recognition", "physical_mechanical", "meta_puzzle"]
      },
      "description": "Secondary puzzle types if hybrid"
    },
    "accessibility_checks": {
      "type": "object",
      "description": "Accessibility check results for this puzzle",
      "properties": {
        "wheelchair_accessible": {"type": "boolean"},
        "color_not_primary": {"type": "boolean"},
        "sufficient_contrast": {"type": "boolean"},
        "visual_alternatives_to_audio": {"type": "boolean"},
        "no_essential_memory_load": {"type": "boolean"},
        "clear_instructions": {"type": "boolean"}
      }
    },
    "hint_structure": {
      "type": "object",
      "description": "Progressive hint layers for this puzzle",
      "properties": {
        "level_1_nudge": {"type": "string"},
        "level_2_guidance": {"type": "string"},
        "level_3_direction": {"type": "string"},
        "level_4_intervention": {"type": "string"}
      }
    }
  }
}
```

## Room Schema

```json
{
  "type": "object",
  "description": "Complete escape room experience",
  "required": ["name", "theme", "puzzles"],
  "properties": {
    "name": {
      "type": "string",
      "description": "Room name"
    },
    "theme": {
      "type": "string",
      "description": "Thematic setting/story"
    },
    "time_limit": {
      "type": "integer",
      "minimum": 15,
      "description": "Time limit in minutes"
    },
    "difficulty_target": {
      "type": "string",
      "enum": ["beginner", "intermediate", "advanced", "expert"],
      "description": "Target difficulty level"
    },
    "puzzles": {
      "type": "array",
      "items": {"$ref": "#/definitions/Puzzle"},
      "description": "All puzzles in the room"
    },
    "narrative_integration": {
      "type": "object",
      "properties": {
        "integration_level": {
          "type": "string",
          "enum": ["decorative", "functional", "integrated"]
        },
        "diegetic_coherence": {"type": "boolean"},
        "environmental_storytelling": {"type": "boolean"}
      }
    },
    "accessibility_features": {
      "type": "array",
      "items": {"type": "string"},
      "description": "List of accessibility accommodations"
    }
  }
}
```

## Analysis Result Schema

```json
{
  "type": "object",
  "description": "Results from puzzle/room analysis",
  "properties": {
    "analysis_type": {
      "type": "string",
      "enum": ["puzzle", "sequence", "room", "accessibility", "narrative"]
    },
    "target": {
      "type": "string",
      "description": "What was analyzed"
    },
    "findings": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "category": {"type": "string"},
          "severity": {"type": "string", "enum": ["critical", "high", "medium", "low", "info"]},
          "description": {"type": "string"},
          "location": {"type": "string"},
          "recommendation": {"type": "string"}
        }
      }
    },
    "metrics": {
      "type": "object",
      "description": "Quantitative measurements",
      "properties": {
        "accessibility_score": {"type": "number"},
        "difficulty_score": {"type": "number"},
        "challenge_density": {"type": "number"},
        "puzzle_variety": {"type": "number"}
      }
    },
    "recommendations": {
      "type": "array",
      "items": {"type": "string"},
      "description": "Actionable improvement recommendations"
    },
    "methodology_applied": {
      "type": "array",
      "items": {"type": "string"},
      "description": "Frameworks and methods used in analysis"
    }
  }
}
```

## Hint Structure Schema

```json
{
  "type": "object",
  "description": "Progressive hint structure for a puzzle",
  "required": ["puzzle_name", "hint_layers"],
  "properties": {
    "puzzle_name": {"type": "string"},
    "puzzle_type": {"type": "string"},
    "difficulty": {"type": "number"},
    "hint_layers": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["level", "content", "trigger"],
        "properties": {
          "level": {
            "type": "string",
            "enum": ["level_1_nudge", "level_2_guidance", "level_3_direction", "level_4_intervention"]
          },
          "content": {"type": "string"},
          "delivery_mechanism": {
            "type": "string",
            "enum": ["environmental", "character", "physical_object", "game_master"]
          },
          "trigger": {"type": "string"},
          "diegetic_integration": {"type": "string"}
        }
      }
    },
    "escalation_strategy": {"type": "string"}
  }
}
```

## Accessibility Issue Schema

```json
{
  "type": "object",
  "description": "Single accessibility issue found during validation",
  "required": ["dimension", "severity", "description", "recommendation"],
  "properties": {
    "dimension": {
      "type": "string",
      "enum": ["physical", "visual", "auditory", "cognitive", "neurodiversity", "age_experience"]
    },
    "severity": {
      "type": "string",
      "enum": ["critical", "high", "medium", "low", "info"]
    },
    "description": {"type": "string"},
    "location": {"type": "string"},
    "recommendation": {"type": "string"},
    "wcag_reference": {"type": "string"}
  }
}
```

## Evaluation Test Case Schema

```json
{
  "type": "object",
  "description": "Test case for skill evaluation",
  "required": ["id", "prompt", "expected_output"],
  "properties": {
    "id": {"type": "integer"},
    "name": {"type": "string"},
    "prompt": {"type": "string"},
    "expected_output": {"type": "string"},
    "files": {
      "type": "array",
      "items": {"type": "string"}
    },
    "assertions": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "name": {"type": "string"},
          "type": {
            "type": "string",
            "enum": ["contains", "excludes", "matches", "structured"]
          },
          "expected": {"type": "string"},
          "description": {"type": "string"}
        }
      }
    },
    "domain": {
      "type": "string",
      "enum": ["puzzle_taxonomy", "flow_pacing", "narrative", "accessibility", "hints", "playtesting"]
    },
    "complexity": {
      "type": "string",
      "enum": ["simple", "medium", "complex"]
    }
  }
}
```

## Configuration Schema

```json
{
  "type": "object",
  "description": "Skill configuration",
  "properties": {
    "skill_name": {"type": "string"},
    "version": {"type": "string"},
    "analysis_settings": {
      "type": "object",
      "properties": {
        "default_analysis_depth": {"type": "string"},
        "include_accessibility_considerations": {"type": "boolean"},
        "detail_level": {"type": "string"}
      }
    },
    "accessibility": {
      "type": "object",
      "properties": {
        "strictness_level": {"type": "string"},
        "dimensions": {"type": "array", "items": {"type": "string"}},
        "wcag_compliance": {"type": "string"}
      }
    },
    "hint_system": {
      "type": "object",
      "properties": {
        "progression_type": {"type": "string"},
        "delivery_mechanisms": {"type": "array", "items": {"type": "string"}},
        "escalation_strategy": {"type": "string"}
      }
    },
    "error_handling": {
      "type": "object",
      "properties": {
        "missing_reference_file": {"type": "string"},
        "unclear_request": {"type": "string"},
        "framework_mismatch": {"type": "string"}
      }
    }
  }
}
```
