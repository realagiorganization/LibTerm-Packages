# Development Plan

## Goal
Maintain a consistent, installable set of LibTerm package zips and validate them automatically.

## Steps
1. Keep each package as a root-level zip named after the command (example: `command_name.zip`).
2. Ensure each zip includes a main Python module named exactly like the zip stem (example: `command_name.py`).
3. Add optional supporting modules inside the same zip.
4. Update or add BDD scenarios when packaging rules change.
5. Run the BDD suite locally before submitting changes.
6. Review the README for accuracy when repository behavior changes.

## External Dependencies
- Python 3.7+ for package scripts and for running validation (LibTerm uses Python 3.7).
- `zip`/`unzip` tools when creating or inspecting package archives.
- `behave` for the BDD test suite in CI.
- GitHub Actions for automated BDD runs.
- `charmbracelet/vhs-action` for generating the terminal demo recording.
- LibTerm (external project) as the package consumer that defines install expectations.

## Local BDD Run
```
python -m pip install --upgrade pip
python -m pip install behave
behave bdd
```
