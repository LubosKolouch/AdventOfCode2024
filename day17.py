import sys
from pathlib import Path


def parse_input(text: str) -> tuple[int, int, int, list[int]]:
    lines = [line.strip() for line in text.strip().splitlines() if line.strip()]
    a = int(lines[0].split(": ")[1])
    b = int(lines[1].split(": ")[1])
    c = int(lines[2].split(": ")[1])
    program = [int(x) for x in lines[3].split(": ")[1].split(",")]
    return a, b, c, program


def run_program(a: int, b: int, c: int, program: list[int]) -> list[int]:
    ip = 0
    out = []

    def combo(op: int) -> int:
        if op <= 3:
            return op
        if op == 4:
            return a
        if op == 5:
            return b
        if op == 6:
            return c
        raise ValueError(f"Invalid combo operand: {op}")

    while ip < len(program):
        opcode = program[ip]
        operand = program[ip + 1]
        if opcode == 0:
            a >>= combo(operand)
        elif opcode == 1:
            b ^= operand
        elif opcode == 2:
            b = combo(operand) & 7
        elif opcode == 3:
            if a != 0:
                ip = operand
                continue
        elif opcode == 4:
            b ^= c
        elif opcode == 5:
            out.append(combo(operand) & 7)
        elif opcode == 6:
            b = a >> combo(operand)
        elif opcode == 7:
            c = a >> combo(operand)
        else:
            raise ValueError(f"Invalid opcode: {opcode}")
        ip += 2

    return out


def solve_part1(text: str) -> str:
    a, b, c, program = parse_input(text)
    return ",".join(str(x) for x in run_program(a, b, c, program))


def solve_part2(text: str) -> int:
    _, b_init, c_init, program = parse_input(text)

    def search(idx: int, current_a: int) -> int | None:
        if idx < 0:
            return current_a
        for d in range(8):
            cand_a = (current_a << 3) | d
            if cand_a == 0:
                continue
            out = run_program(cand_a, b_init, c_init, program)
            if out == program[idx:]:
                res = search(idx - 1, cand_a)
                if res is not None:
                    return res
        return None

    ans = search(len(program) - 1, 0)
    if ans is None:
        raise RuntimeError("No solution found for Part 2")
    return ans


def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    text = path.read_text(encoding="utf-8")
    print(f"Part 1: {solve_part1(text)}")
    print(f"Part 2: {solve_part2(text)}")


if __name__ == "__main__":
    main()
