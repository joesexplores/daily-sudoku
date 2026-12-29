# Daily Sudoku

[Browse the archive](puzzles/) and choose a date. Fill every row, column and 3×3 box with the digits 1 through 9. Open **Reveal solution** to check your answer.

GitHub Actions generates a puzzle at 9:23 AM Detroit time with a second attempt at 5:23 PM. Each date seeds a shuffled grid. The generator removes symmetric pairs of clues only when a solver confirms that exactly one solution remains.

Run `python3 sudoku.py` with Python 3.9+ to generate today's file locally. A second run leaves the existing file unchanged.

Under **Actions → Daily Sudoku**, use **Run workflow** to retry or the **…** menu to disable the schedule.
