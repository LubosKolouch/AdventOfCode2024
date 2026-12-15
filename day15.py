from collections import deque
from pathlib import Path
import sys

DIRS = {
    "^": (-1, 0),
    "v": (1, 0),
    "<": (0, -1),
    ">": (0, 1),
}


def parse_input(text: str) -> tuple[list[str], str]:
    grid_part, moves_part = text.strip().split("\n\n", 1)
    grid = grid_part.splitlines()
    moves = "".join(moves_part.split())
    return grid, moves


def solve_part1(raw_grid: list[str], moves: str) -> int:
    grid = [list(row) for row in raw_grid]
    r = c = 0
    for ri, row in enumerate(grid):
        for ci, ch in enumerate(row):
            if ch == "@":
                r, c = ri, ci
                grid[ri][ci] = "."

    for move in moves:
        dr, dc = DIRS[move]
        nr, nc = r + dr, c + dc
        while grid[nr][nc] == "O":
            nr += dr
            nc += dc
        if grid[nr][nc] == "#":
            continue
        if (nr, nc) != (r + dr, c + dc):
            grid[nr][nc] = "O"
            grid[r + dr][c + dc] = "."
        r += dr
        c += dc

    return sum(
        100 * ri + ci
        for ri, row in enumerate(grid)
        for ci, ch in enumerate(row)
        if ch == "O"
    )


def solve_part2(raw_grid: list[str], moves: str) -> int:
    expand = {"#": "##", "O": "[]", ".": "..", "@": "@."}
    grid = [list("".join(expand[ch] for ch in row)) for row in raw_grid]
    r = c = 0
    for ri, row in enumerate(grid):
        for ci, ch in enumerate(row):
            if ch == "@":
                r, c = ri, ci
                grid[ri][ci] = "."

    for move in moves:
        dr, dc = DIRS[move]
        nr, nc = r + dr, c + dc

        if grid[nr][nc] == "#":
            continue
        if grid[nr][nc] == ".":
            r, c = nr, nc
            continue

        if dr == 0:
            ec = nc
            while grid[r][ec] in ("[", "]"):
                ec += dc
            if grid[r][ec] == "#":
                continue
            step = -dc
            for col in range(ec, c, step):
                grid[r][col] = grid[r][col + step]
            grid[r][c + dc] = "."
            c += dc
        else:
            boxes: set[tuple[int, int]] = set()
            q: deque[tuple[int, int]] = deque()
            start_box = (nr, nc) if grid[nr][nc] == "[" else (nr, nc - 1)
            boxes.add(start_box)
            q.append(start_box)
            blocked = False

            while q and not blocked:
                br, bc = q.popleft()
                nxt_r = br + dr
                for col in (bc, bc + 1):
                    ch = grid[nxt_r][col]
                    if ch == "#":
                        blocked = True
                        break
                    if ch == "[":
                        nb = (nxt_r, col)
                        if nb not in boxes:
                            boxes.add(nb)
                            q.append(nb)
                    elif ch == "]":
                        nb = (nxt_r, col - 1)
                        if nb not in boxes:
                            boxes.add(nb)
                            q.append(nb)

            if blocked:
                continue

            for br, bc in boxes:
                grid[br][bc] = "."
                grid[br][bc + 1] = "."
            for br, bc in boxes:
                grid[br + dr][bc] = "["
                grid[br + dr][bc + 1] = "]"
            r = nr

    return sum(
        100 * ri + ci
        for ri, row in enumerate(grid)
        for ci, ch in enumerate(row)
        if ch == "["
    )


def solve(text: str) -> tuple[int, int]:
    raw_grid, moves = parse_input(text)
    return solve_part1(raw_grid, moves), solve_part2(raw_grid, moves)


def main() -> None:
    input_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("input15.txt")
    p1, p2 = solve(input_path.read_text())
    print(f"Part 1: {p1}")
    print(f"Part 2: {p2}")


if __name__ == "__main__":
    main()
