# HEALTHLAB — The Invisible Germs: A Day in Aarav's Life

A native Scratch 3 (`.sb3`) educational game and interactive story generated programmatically using Python's standard library.

## Purpose

HEALTHLAB teaches hygiene and germ awareness through an interactive day in Aarav's life. The generated `.sb3` archive uses native Scratch 3 sprites, vector costumes, backdrops, blocks, variables, lists, and broadcasts—requiring no external runtime once opened in Scratch.

## Requirements

- **Python:** `3.13.12` (standard library only; no third-party packages required)

## Setup & Activation

From the project root (`HealthyIndia/`), activate the local virtual environment in PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

## Running the Generator

Activate `.venv` and run:

```powershell
# Build the Phase 10 complete HEALTHLAB game (dist/healthlab_final.sb3)
python -m src.assets.voice_generator
python src/build_healthlab.py --target final

# Build the Phase 9 evening home & Healthy India project (dist/healthlab_home.sb3)
python src/build_healthlab.py --target home

# Build the Phase 8.3 corrected voiced project (dist/healthlab_voiced_v3.sb3)
python src/build_healthlab.py --target voiced_v3

# Build the Phase 8.2 enhanced hand-germ voiced project (dist/healthlab_voiced_v2.sb3)
python src/build_healthlab.py --target voiced_v2

# Build the Phase 8.1 fully voiced project (dist/healthlab_voiced.sb3)
python src/build_healthlab.py --target voiced

# Build the Phase 8 school & food-safety project (dist/healthlab_school.sb3)
python src/build_healthlab.py --target school

# Build the Phase 5 reusable scene & dialogue framework (dist/healthlab_framework.sb3)
python src/build_healthlab.py --target framework

# Build the Phase 4 proof of concept (dist/healthlab_poc.sb3)
python src/build_healthlab.py --target poc
```

## Output Location

The final generated `.sb3` file will be saved in:

```text
dist/
```

## Testing Requirement

Every generated `.sb3` file must be opened and tested directly in the official Scratch platform (Scratch Web Editor at `https://scratch.mit.edu/projects/editor/` or Scratch Desktop) to verify visual rendering, interactivity, and playability.

## Documentation

- [Scratch 3 SB3 Format Specification](docs/SCRATCH_SB3_FORMAT.md)
- [HEALTHLAB Build Architecture](docs/HEALTHLAB_BUILD_ARCHITECTURE.md)
- [HEALTHLAB Game Framework](docs/HEALTHLAB_GAME_FRAMEWORK.md)
- [HEALTHLAB Voiceover System](docs/HEALTHLAB_VOICEOVER_SYSTEM.md)

