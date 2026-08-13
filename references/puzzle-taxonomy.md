# Puzzle Taxonomy Framework

Complete classification system for escape room puzzles based on research from Nicholson (2015, 2016), Kim & Kim (2017), and industry practice.

## Table of Contents
1. [Primary Puzzle Types](#primary-puzzle-types)
2. [Design Patterns by Type](#design-patterns-by-type)
3. [Type-Specific Considerations](#type-specific-considerations)
4. [Hybrid and Meta-Puzzles](#hybrid-and-meta-puzzles)
5. [Classification Decision Tree](#classification-decision-tree)
6. [Common Pitfalls by Type](#common-pitfalls-by-type)

---

## Primary Puzzle Types

### 1. Lock-and-Key Puzzles

**Definition**: Player must find an object (key) and use it to access something (lock). The most fundamental escape room puzzle type.

**Subtypes:**
- **Physical Key-Lock**: Traditional key and lock mechanism
- **Informational Key-Lock**: Code/password combination
- **Object-Lock**: Placing correct object in correct location
- **Multi-Key**: Multiple items required for single lock
- **Key-Chain**: Sequential unlocking where each reveals the next

**Examples:**
- Find key in drawer → Open locked box
- Solve math problem → Get combination → Open safe
- Arrange colored stones → Reveal hidden compartment

---

### 2. Sequence Puzzles

**Definition**: Player must perform actions in a specific order or discover an inherent sequence.

**Subtypes:**
- **Linear Sequence**: A → B → C in order
- **Branching Sequence**: Multiple path options that converge
- **Temporal Sequence**: Time-based ordering
- **Reconstruction Sequence**: Reassemble ordered elements
- **Pattern Sequence**: Identify and continue a pattern

**Examples:**
- Pull books in chronological order
- Activate switches in sequence based on clues
- Arrange timeline events correctly
- Complete pattern: 2, 4, 8, 16, ?

---

### 3. Pattern-Recognition Puzzles

**Definition**: Player must identify, match, or create patterns across information or objects.

**Subtypes:**
- **Visual Pattern**: Color, shape, spatial arrangements
- **Logical Pattern**: Number sequences, logical relationships
- **Semantic Pattern**: Word associations, categories
- **Cross-Modal Pattern**: Pattern across different types (e.g., sound to visual)
- **Hidden Pattern**: Pattern not immediately visible

**Examples:**
- Match symbols based on shared property
- Find numbers that follow same rule
- Identify words from same category
- Translate colored dots to numbers

---

### 4. Physical/Mechanical Puzzles

**Definition**: Puzzles requiring physical manipulation, dexterity, or physical problem-solving.

**Subtypes:**
- **Manipulation**: Moving, arranging, connecting physical objects
- **Dexterity**: Skill-based physical tasks
- **Environmental**: Using room features as puzzle elements
- **Construction**: Building or assembling physical structures
- **Force/Pressure**: Applying physical pressure or weight

**Examples:**
- Manipulate sliding panel to reveal latch
- Guide object through maze using gravity
- Assemble components to create tool
- Apply pressure to multiple switches simultaneously

---

### 5. Meta-Puzzles

**Definition**: Puzzles that operate at a higher level, often requiring players to step back and see the "big picture" or connect across multiple puzzles.

**Subtypes:**
- **Integration Meta**: Combining solutions from multiple puzzles
- **Layer Meta**: Puzzle revealed only after solving others
- **Perspective Shift**: Requires seeing from different angle/viewpoint
- **Rule-Breaking**: Meta-puzzles that intentionally subvert expectations
- **Fourth Wall**: Puzzles that acknowledge the game nature

**Examples:**
- Use answers from three puzzles to unlock final solution
- Notice that puzzle answers spell out final code
- Realize puzzle clues only make sense when viewing entire room
- Instructions that hint at their own solution method

---

## Design Patterns by Type

### Lock-and-Key Design Patterns

**Pattern 1: Key Discovery Chain**
```
Clue A → Location B → Key C → Lock D → Reward E
```

**Pattern 2: Multi-Lock Dependency**
```
Key A + Key B + Key C → Master Lock D
```

**Pattern 3: Key Transformation**
```
Object A → Process B → Key C
```

**Best Practices:**
- Make keys and their corresponding locks thematically coherent
- Avoid "red key, red lock" obvious matching unless intentional
- Consider key transport - can player carry it?
- Plan for what happens if key is lost/dropped during game

---

### Sequence Design Patterns

**Pattern 1: Clued Sequence**
```
Hint: "Time waits for no one" → Clock order 1-12
```

**Pattern 2: Revealed Sequence**
```
First step reveals second, second reveals third
```

**Pattern 3: Parallel Sequences**
```
Multiple sequence paths that must be synchronized
```

**Best Practices:**
- Provide clear sequence indicators
- Consider what happens if sequence is done wrong
- Build in confirmation feedback
- Avoid sequence puzzles that require restarting from scratch if wrong

---

### Pattern-Recognition Design Patterns

**Pattern 1: Attribute Matching**
```
Items share hidden attribute → Group by attribute
```

**Pattern 2: Transformation Pattern**
```
Input A → Rule B → Output C
```

**Pattern 3: Elimination Pattern**
```
All options except one share property → Identify outlier
```

**Best Practices:**
- Keep patterns within intended difficulty range
- Provide adequate examples to establish pattern
- Avoid ambiguous or over-complex patterns
- Consider color-blindness and visual accessibility

---

### Physical/Mechanical Design Patterns

**Pattern 1: Environmental Integration**
```
Room feature (light switch, vent, etc.) becomes puzzle element
```

**Pattern 2: Tool Construction**
``
Combine objects to create needed tool
```

**Pattern 3: Physical Logic**
```
Physical arrangement represents logical relationship
```

**Best Practices:**
- Ensure physical elements can withstand repeated use
- Consider accessibility - not all players have equal dexterity
- Provide alternatives for players with physical limitations
- Test for durability and safety

---

### Meta-Puzzle Design Patterns

**Pattern 1: Answer Integration**
```
Collect answers from puzzles A, B, C → Use in puzzle D
```

**Pattern 2: Perspective Reveal**
```
Step back → Notice larger pattern across room
```

**Pattern 3: Rule Exception**
``
One puzzle intentionally breaks established rules → Signals meta
```

**Best Practices:**
- Ensure meta-puzzles don't feel unfair or devaluing
- Provide subtle hints that meta layer exists
- Don't make meta-puzzles essential for basic completion
- Reward but don't require meta thinking

---

## Type-Specific Considerations

### Lock-and-Key Considerations

**Accessibility:**
- Can key be reached by wheelchair users?
- Are locks operable with limited hand dexterity?
- Can color-coded keys be distinguished by colorblind players?

**Playtesting:**
- Do players search logically or randomly?
- How long before key is found?
- Is lock mechanism intuitive?

**Common Issues:**
- Key found too early/late relative to lock
- Lock mechanics unclear
- Key appears decorative rather than functional

---

### Sequence Considerations

**Accessibility:**
- Can sequence be completed with memory aids?
- Is sequence notation clear for all cognitive abilities?
- Are there alternative indicators beyond just one type?

**Playtesting:**
- Do players recognize sequence exists?
- How many attempts before correct sequence?
- Do players give up on sequence puzzles?

**Common Issues:**
- Sequence too long to remember
- Insufficient clues for sequence order
- No feedback for incorrect attempts

---

### Pattern-Recognition Considerations

**Accessibility:**
- Pattern doesn't rely solely on one sensory channel
- Alternative ways to perceive pattern
- Time pressure doesn't disadvantage processing speed differences

**Playtesting:**
- How quickly is pattern recognized?
- Do players see unintended patterns?
- Is pattern satisfying or frustrating to solve?

**Common Issues:**
- Pattern too subtle or too obvious
- Multiple plausible patterns create ambiguity
- Pattern requires domain knowledge not all players have

---

### Physical/Mechanical Considerations

**Accessibility:**
- Can puzzle be solved with limited mobility?
- Does it require strength beyond typical range?
- Are there alternative approaches for different abilities?

**Playtesting:**
- How durable are physical elements?
- Do players force or break mechanisms?
- Is physical manipulation satisfying or annoying?

**Common Issues:**
- Mechanism jams or fails
- Physical solution feels like work, not puzzle
- No clear feedback for correct/incorrect actions

---

### Meta-Puzzle Considerations

**Accessibility:**
- Meta layer doesn't require neurotypical cognition
- Players who don't see meta can still complete room
- Alternative paths for linear vs. meta thinkers

**Playtesting:**
- Do players notice meta layer exists?
- Does meta feel rewarding or unfair?
- How does meta-discovery affect group dynamics?

**Common Issues:**
- Meta-puzzle feels like "cheating"
- Meta-solution invalidates previous work
- Meta-reveal comes too late to be useful

---

## Hybrid and Meta-Puzzles

### Hybrid Classifications

Most escape room puzzles blend multiple types:

**Type Blends:**
- **Lock-and-Key + Pattern**: Find key using pattern recognition
- **Sequence + Physical**: Physical actions in sequence
- **Meta + Lock-and-Key**: Meta-puzzle that reveals key location

**Dominant Type Rule:**
When classifying hybrids, identify the primary challenge type:
- Is main challenge finding key? → Lock-and-Key
- Is main challenge determining order? → Sequence
- Is main challenge seeing pattern? → Pattern-Recognition

---

## Classification Decision Tree

```
START: What is the PRIMARY challenge?

Does player need to FIND something to UNLOCK something else?
├─ Yes → LOCK-AND-KEY
└─ No → Continue

Does player need to perform actions in SPECIFIC ORDER?
├─ Yes → SEQUENCE
└─ No → Continue

Does player need to RECOGNIZE or CREATE a PATTERN?
├─ Yes → PATTERN-RECOGNITION
└─ No → Continue

Does player need to MANIPULATE PHYSICAL objects/elements?
├─ Yes → PHYSICAL/MECHANICAL
└─ No → Continue

Does solution require SEEING BIG PICTURE or CONNECTING puzzles?
├─ Yes → META-PUZZLE
└─ No → Re-analyze primary challenge
```

---

## Common Pitfalls by Type

### Lock-and-Key Pitfalls

1. **Red Key, Red Lock**: Too-obvious matching
2. **Key Hunt**: Random searching without logical clues
3- **Locked Key**: Key needed to get key (circular dependency)
4. **Key Overload**: Too many keys to track

### Sequence Pitfalls

1. **Arbitrary Order**: No logical reason for sequence
2. **Memory Tax**: Sequence too long to remember
3. **No Feedback**: Player doesn't know if on right track
4. **Brute Force**: Short sequence can be guessed

### Pattern-Recognition Pitfalls

1. **False Patterns**: Players see unintended patterns
2. **Cultural Bias**: Pattern assumes specific knowledge
3. **Sensory Overload**: Pattern too complex to perceive
4. **Single Solution**: Multiple valid patterns but only one "works"

### Physical/Mechanical Pitfalls

1. **Durability Failure**: Mechanism breaks under use
2. **Dexterity Gate**: Excludes players with limited mobility
3. **Force Solution**: "Just wiggle it until it works"
4. **Safety Issues**: Pinch points, heavy objects, etc.

### Meta-Puzzle Pitfalls

1. **Unfair Meta**: Solution feels like cheating
2. **Timing Issues**: Meta-reveal after need has passed
3. **Frustration**: Meta invalidates previous effort
4. **Obscurity**: Meta layer never noticed

---

## Quick Reference Checklist

When designing or analyzing a puzzle:

**Classification:**
- [ ] Identify primary type
- [ ] Note any secondary/hybrid elements
- [ ] Check if meta-layer exists

**Design Review:**
- [ ] Apply type-specific best practices
- [ ] Check against type-specific pitfalls
- [ ] Verify accessibility considerations

**Playtest Prep:**
- [ ] Prepare type-specific observation questions
- [ ] Plan for type-common failure modes
- [ ] Create appropriate measurement criteria

---

*This framework synthesizes research from Nicholson (2015, 2016), Kim & Kim (2017), and industry practice. See SECOND-BRAIN-KNOWLEDGE-PAPER.md for source details.*
