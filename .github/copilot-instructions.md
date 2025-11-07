<!-- .github/copilot-instructions.md - guidance for AI coding agents -->

# Copilot instructions for this repository

This is a very small, single-script Python project used for teaching/example purposes. The file of interest is `rock_paper_scissors.py` at the repository root.

Key points for an AI contributor:

- Big picture: this repo currently contains a single Python script (an empty or simple game implementation). There are no services, no tests, and no packaging configuration. Changes should preserve simplicity and be clearly documented in a README.

- How to run (developer workflow):
  - On Windows PowerShell: `python "rock_paper_scissors.py"` (from the repository root).

- Project-specific patterns and expectations:
  - Keep logic contained in functions and avoid top-level side effects. Prefer an entrypoint guarded by `if __name__ == "__main__":`.
  - Favor small, well-named functions (e.g., `get_player_move()`, `compute_winner(a,b)`, `cli_loop()`) so the maintainer (a student) can follow easily.
  - Use simple standard-library only code unless adding a test harness (`pytest`) — when adding dependencies, update `requirements.txt`.

- Tests and CI:
  - There are no tests or CI configs present. If you add tests, include `pytest` and a minimal `tests/` folder. Run tests locally with `pytest`.

- When editing or extending the project, prefer the following concrete, low-risk tasks:
  1. Add a clear `README.md` describing how to run the script and what it does.
  2. Move game logic into pure functions (no input()/print() in core logic) and add a thin CLI wrapper.
  3. Add unit tests for core logic (examples: winner computation, input validation).

- Examples of acceptable edits:
  - Add `def compute_winner(player, computer):` to centralize win logic and add tests for it.
  - Add CLI parsing for a `--rounds` integer argument using `argparse` and update README.

- Things to avoid or be cautious about:
  - Don't introduce heavy frameworks or complex build systems — this is a teaching repo.
  - Avoid changing directory structure without justification; keep single-file simplicity unless adding tests or docs.

If you need clarification about intended behavior, add a short note in the PR describing assumptions (player input format, allowed moves, tie rules). Ask the repo owner to confirm changes that add new files beyond docs/tests.

If this guidance should be expanded (for example: repo will become multi-module or add CI), tell me which direction and I will update this file.
