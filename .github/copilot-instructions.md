# Copilot Instructions for AI Coding Agents

## Project Overview
This workspace contains a set of Python scripts organized by topic in section folders (e.g., `Section1/`, `Section2/`). Each file demonstrates a core Python concept (e.g., dictionaries, lists, sets, string formatting). There is no complex architecture or cross-file dependencies—each script is self-contained and focused on a single topic.

## Key Patterns and Conventions
**File Structure:**
  - All code is in section folders (e.g., `Section1/`, `Section2/`), with each file named after the Python concept it demonstrates (e.g., `dictionaries.py`, `lists.py`).
  - No submodules, packages, or class-based architecture—scripts are flat and procedural.
- **Code Style:**
  - Use clear, concise variable names that reflect the concept being demonstrated.
  - Prefer simple, illustrative examples over production-level robustness.
  - Each script should be runnable independently.
- **Content Requirements:**
  - In addition to basic examples, include edge cases, best practices, and "good to know" tips relevant to the concept (see `ifconditionals.py` for reference).
  - Demonstrate common pitfalls and how to avoid them when appropriate.
- **Documentation:**
  - Add inline comments to explain non-obvious lines, especially where a concept, edge case, or best practice is being demonstrated.
  - No docstrings or external documentation required for these scripts.

## Developer Workflows
**Running Scripts:**
  - Run any script directly: `python <SectionFolder>/<filename>.py` (e.g., `python Section2/ifconditionals.py`)
  - No build or test system is present or required.
**Adding New Examples:**
  - Place new concept scripts in the appropriate section folder (e.g., `Section1/`, `Section2/`).
  - Name the file after the concept (e.g., `functions.py`, `loops.py`).
  - Follow the style and structure of existing files.

## Integration and Dependencies
- No external dependencies or requirements files are present.
- No integration with external services or APIs.

## Examples
- See `Section1/dictionaries.py` for a typical example of a concept-focused script.
- See `Section2/ifconditionals.py` for a more comprehensive example including edge cases and best practices.
- Each file is intended to be minimal, focused on clarity, and educational for learners.

---

**For AI agents:**
- Do not introduce frameworks, complex patterns, or external dependencies.
- Keep all code and examples self-contained within a single file.
- When in doubt, match the style, completeness, and clarity of the most comprehensive scripts in any section folder (e.g., include edge cases and best practices as in `Section2/ifconditionals.py`).
