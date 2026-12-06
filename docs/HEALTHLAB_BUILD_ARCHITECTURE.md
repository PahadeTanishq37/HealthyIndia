# HEALTHLAB — Build Architecture & Specification

This document defines the Python 3.13 standard-library architecture for generating **HEALTHLAB — The Invisible Germs: A Day in Aarav's Life** as a native Scratch 3.0 (`.sb3`) project.

---

## 1. Proposed Module Structure

```text
HealthyIndia/
├── src/
│   ├── build_healthlab.py          # Main orchestrator: builds Stage, Sprites, assets, validates & packages .sb3
│   ├── scratch/                    # Core native Scratch 3 builder & validator
│   │   ├── __init__.py
│   │   ├── ids.py                  # Deterministic/unique ID generator (blocks, variables, lists, broadcasts)
│   │   ├── project.py              # Project, Stage, Sprite, Variable, List, Broadcast, Monitor models
│   │   ├── blocks.py               # Native block, input, field, shadow, and script-stack builder
│   │   ├── validator.py            # Pre-package structural, referential, and asset integrity validator
│   │   └── packager.py             # Writes project.json + MD5-named assets into a .sb3 ZIP archive
│   └── assets/                     # Procedural SVG & WAV asset generators + asset registration helpers
│       ├── registry.py             # Computes MD5 hashes, reads WAV metadata, registers costumes/sounds
│       ├── backgrounds/            # Scene backdrop SVG generators
│       ├── characters/             # Aarav, Germs, and NPC SVG costume generators
│       ├── objects/                # Soap, water, food, toothbrush, etc. SVG generators
│       ├── ui/                     # Buttons, meters, cards SVG generators
│       └── sounds/                 # Simple PCM .wav sound effect generators (using wave + struct)
├── tests/
│   └── test_sb3_validation.py      # Automated unittest suite verifying generated .sb3 structure & invariants
└── dist/
    └── healthlab.sb3               # Final generated Scratch 3 project archive
```

---

## 2. Module Responsibilities

| Module | Responsibility |
| :--- | :--- |
| `src/scratch/ids.py` | Generates collision-free, human-readable or deterministic unique IDs (e.g., `blk_0001`, `var_hygiene`, `bcast_wash`) and tracks all issued IDs to guarantee zero duplicates. |
| `src/scratch/project.py` | Provides lightweight dataclasses/builders for `ScratchProject`, `Stage`, `Sprite`, variables, lists, broadcasts, and stage monitors, exporting valid `project.json` dictionaries. |
| `src/scratch/blocks.py` | Constructs native Scratch 3 block dictionaries, manages `parent`/`next` doubly-linked chains, nests `SUBSTACK` and reporter/boolean inputs, attaches required shadow blocks, and tracks top-level `(x, y)` script placement. |
| `src/assets/registry.py` | Computes MD5 digests (`hashlib.md5`) of SVG/WAV bytes, builds `assetId` / `md5ext` metadata, extracts `rate` and `sampleCount` from WAVs via `wave`, and stores raw asset bytes for packaging. |
| `src/scratch/validator.py` | Validates the complete in-memory project and final `.sb3` archive against all structural, referential, and asset rules before and after ZIP creation. |
| `src/scratch/packager.py` | Serializes `project.json` (UTF-8 JSON) and writes it alongside every unique `md5ext` asset file into `dist/healthlab.sb3` using `zipfile.ZipFile` (`ZIP_DEFLATED`). |
| `src/build_healthlab.py` | High-level project assembly script that wires scenes, sprites, variables, broadcasts, and scripts together, runs validation, and outputs `dist/healthlab.sb3`. |

---

## 3. Data Flow

```text
[1. Asset Generators (SVG / WAV)]
        │  raw bytes + name + rotation center
        ▼
[2. Asset Registry (MD5 + metadata)]
        │  Costume/Sound dicts + {md5ext: bytes}
        ▼
[3. Project & Target Builders] ◄── [4. Block & Script Stack Builder]
   (Stage, Sprites, Vars, Lists,       (opcodes, inputs, fields, shadows,
    Broadcasts, Monitors)               parent/next links, topLevel x/y)
        │
        ▼
[5. Pre-Package Validator] ──(fail)──► Raise clear ValidationError
        │ (pass)
        ▼
[6. SB3 ZIP Packager] ──► dist/healthlab.sb3
        │
        ▼
[7. Post-Package Archive Validator & Manual Scratch Editor Test]
```

---

## 4. Native Block-Generation Strategy

To ensure every script is 100% native, draggable, and editable in Scratch's block editor:

1. **Unique Block IDs (`ids.py`)**: Every block created in a target receives a unique string ID from a centralized `IdRegistry`. Duplicate IDs raise an immediate error.
2. **Script Stack Builder (`ScriptBuilder` / `stack(...)`)**:
   - Scripts are built as explicit **stacks** starting from a `topLevel: true` hat block (with explicit non-overlapping `(x, y)` workspace coordinates, e.g., spaced vertically or horizontally in a grid so scripts never pile on top of each other in the editor).
   - Sequential blocks are chained automatically: `prev_block["next"] = curr_id` and `curr_block["parent"] = prev_id`.
3. **C-Block & Reporter Nesting**:
   - Helper methods for `if_then`, `if_else`, `repeat`, and `forever` accept child block lists for `SUBSTACK` / `SUBSTACK2`, automatically setting `inputs["SUBSTACK"] = [2, first_child_id]` and `first_child["parent"] = c_block_id`.
   - Reporter and boolean helper functions (e.g., `var_reporter(var_ref)`, `op_equals(a, b)`, `sensing_touching(target)`) attach to host inputs with `parent = host_id`, `topLevel = False`, and `inputs[key] = [3, reporter_id, default_shadow]` (or `[2, reporter_id]` for boolean sockets).
4. **Shadow Blocks**:
   - Inline primitives (`[1, [4, "10"]]`, `[1, [10, "Hello"]]`) are used for standard number/text inputs.
   - Dedicated shadow menu blocks (`shadow: True`, `topLevel: False`, `parent: host_id`) are generated automatically for blocks that require menu shadows (e.g., `looks_costume` inside `looks_switchcostumeto`, `sound_sounds_menu` inside `sound_playuntildone`).
5. **Typed Variable, List, and Broadcast References**:
   - Variables, lists, and broadcasts are registered once on the Stage (or target) and return typed reference objects (`VarRef`, `ListRef`, `BroadcastRef`).
   - Block builders accept only these reference objects—never raw unvalidated strings—preventing typo-induced broken references.

---

## 5. Validation Strategy & Checklist

A successful ZIP write alone is **never** treated as proof of a valid Scratch project. Both `src/scratch/validator.py` and `tests/test_sb3_validation.py` must enforce the following checklist:

### Automated Checks (Python)
- [ ] **ZIP Archive Integrity**: `zipfile.ZipFile.testzip()` returns `None` (no corrupt CRC/headers).
- [ ] **`project.json` Parsing**: `project.json` exists at archive root and parses as valid UTF-8 JSON.
- [ ] **Required Top-Level Structure**: `targets`, `monitors`, `extensions`, `meta` exist; `targets[0]["isStage"] is True`; all subsequent targets have `isStage is False` and unique `name`s.
- [ ] **Asset Existence & Hash Integrity**: Every `md5ext` referenced in any target's `costumes` or `sounds` exists at the root of the ZIP, and its actual MD5 hash matches `assetId`. No orphan unused files exist in the ZIP.
- [ ] **Unique Target & Block IDs**: All block IDs, variable IDs, list IDs, and broadcast IDs are unique where required; no empty/null IDs.
- [ ] **Valid Block Relationships**:
  - Every `topLevel: True` block has `parent is None` and numeric `x`, `y`.
  - Every `topLevel: False` block has a non-null `parent` that exists in the same target's `blocks`.
  - Every `next` points to an existing block ID whose `parent` points back to the current block (no dangling or asymmetric links).
  - Every block ID referenced in `inputs` exists in the same target's `blocks` and has `parent` pointing to the enclosing block.
  - No cycles in `next` / `parent` chains.
- [ ] **Variable & List References**: Every variable/list ID used in `fields` or `[12, ...]` / `[13, ...]` inputs exists in either the current target's or the Stage's `variables` / `lists`.
- [ ] **Broadcast References**: Every broadcast ID used in `fields.BROADCAST_OPTION` or `[11, ...]` inputs exists in `Stage.broadcasts`.
- [ ] **Costume & Backdrop References**: Every target has at least one costume/backdrop, `0 <= currentCostume < len(costumes)`, and any costume/backdrop name referenced by switch blocks exists.

### Manual Verification Checks (Official Scratch Platform)
- [ ] **Opens Cleanly**: Opens in the official Scratch Web Editor (`https://scratch.mit.edu/projects/editor/`) or Scratch Desktop without error dialogs or missing-asset `?` placeholders.
- [ ] **Script Execution**: Clicking the Green Flag executes the test/game scripts as expected.
- [ ] **Editable Native Blocks**: Opening the Code tab for the Stage and Sprites displays readable, properly connected, draggable native Scratch blocks.

---

## 6. Known Technical Risks & Mitigations

| Risk | Impact | Mitigation |
| :--- | :--- | :--- |
| **Incorrect shadow menu opcodes/fields** | Scratch fails to load a sprite or shows blank dropdowns. | Verify every block opcode, input name, and shadow menu pattern with a minimal `.sb3` proof-of-concept in Phase 4 before building the full game. |
| **SVG rendering quirks in Scratch** | Costumes/backdrops appear clipped, off-center, or invisible. | Use standard SVG 1.1 primitives (`rect`, `circle`, `ellipse`, `path`, `polygon`, `text`) with explicit `viewBox`, `width`, `height`, and matching `rotationCenterX`/`rotationCenterY`. |
| **Overlapping top-level scripts** | Scripts stack on top of each other in the editor, making them hard to read/edit. | Auto-layout top-level scripts on a clean `(x, y)` grid per target. |
| **Broken block parent/next pointers** | Scratch silently drops disconnected blocks or crashes on load. | Enforce bidirectional link construction in `blocks.py` and verify symmetry + acyclicity in `validator.py`. |
