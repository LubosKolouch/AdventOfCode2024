from collections import deque
from pathlib import Path
import sys


def solve(grid: list[str]) -> tuple[int, int]:
    rows = len(grid)
    cols = len(grid[0])
    visited = [[False] * cols for _ in range(rows)]
    total_p1 = 0
    total_p2 = 0

    dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    perp = {
        (-1, 0): (0, -1),
        (1, 0): (0, -1),
        (0, -1): (-1, 0),
        (0, 1): (-1, 0),
    }

    for r0 in range(rows):
        for c0 in range(cols):
            if visited[r0][c0]:
                continue
            plant = grid[r0][c0]
            q = deque([(r0, c0)])
            visited[r0][c0] = True
            region = set()
            while q:
                r, c = q.popleft()
                region.add((r, c))
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and not visited[nr][nc] and grid[nr][nc] == plant:
                        visited[nr][nc] = True
                        q.append((nr, nc))

            area = len(region)
            perimeter = 0
            sides = 0
            for r, c in region:
                for dr, dc in dirs:
                    if (r + dr, c + dc) not in region:
                        perimeter += 1
                        pdr, pdc = perp[(dr, dc)]
                        pr, pc = r + pdr, c + pdc
                        if not ((pr, pc) in region and (pr + dr, pc + dc) not in region):
                            sides += 1

            total_p1 += area * perimeter
            total_p2 += area * sides

    return total_p1, total_p2


def main() -> None:
    input_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("input12.txt")
    lines = input_path.read_text().strip().splitlines()
    p1, p2 = solve(lines)
    print(f"Part 1: {p1}")
    print(f"Part 2: {p2}")


if __name__ == "__main__":
    main()
