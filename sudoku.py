"""Generate a reproducible daily Sudoku with a single solution."""
from datetime import datetime
from pathlib import Path
from random import Random
from zoneinfo import ZoneInfo

DIGITS = set(range(1, 10))


def solutions(grid, limit=2):
    best = None
    for i, value in enumerate(grid):
        if value:
            continue
        r, c = divmod(i, 9)
        box = (r // 3) * 27 + (c // 3) * 3
        choices = DIGITS.difference(grid[r*9:r*9+9], grid[c::9],
                                    (grid[box+j] for j in (0,1,2,9,10,11,18,19,20)))
        if not choices:
            return 0
        if best is None or len(choices) < len(best[1]):
            best = i, choices
            if len(choices) == 1:
                break
    if best is None:
        return 1
    i, choices = best
    total = 0
    for n in choices:
        grid[i] = n
        total += solutions(grid, limit-total)
        grid[i] = 0
        if total >= limit:
            break
    return total


def generate(day):
    rng = Random(day)
    def order():
        return [3*b+j for b in rng.sample(range(3), 3)
                for j in rng.sample(range(3), 3)]
    rows, cols = order(), order()
    digits = rng.sample(range(1, 10), 9)
    answer = [digits[(3*r+r//3+c) % 9] for r in rows for c in cols]
    puzzle = answer.copy()
    for i in rng.sample(range(40), 40):
        puzzle[i] = puzzle[80-i] = 0
        if solutions(puzzle) != 1:
            puzzle[i], puzzle[80-i] = answer[i], answer[80-i]
        if puzzle.count(0) >= 48:
            break
    return puzzle, answer


def board(grid):
    lines = []
    for i in range(0, 81, 9):
        if i in (27, 54):
            lines.append('------+-------+------')
        row = [str(n or '·') for n in grid[i:i+9]]
        lines.append(' | '.join(' '.join(row[j:j+3]) for j in (0, 3, 6)))
    return '\n'.join(lines)


def publish(day):
    path = Path('puzzles') / day[:4] / f'{day}.md'
    if path.exists():
        return
    puzzle, answer = generate(day)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"""# Sudoku · {day}

```
{board(puzzle)}
```

<details>
<summary>Reveal solution</summary>

```
{board(answer)}
```

</details>
""", encoding='utf-8')


if __name__ == '__main__':
    publish(datetime.now(ZoneInfo('America/Detroit')).date().isoformat())
