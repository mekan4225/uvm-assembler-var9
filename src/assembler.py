"""Ассемблер для учебной виртуальной машины (Вариант 9)."""

import argparse
import sys

MNEMONICS = {
    "LOAD_CONST": (33, ["B", "C"]),
    "READ_MEM": (36, ["B", "C"]),
    "WRITE_MEM": (6, ["B", "C", "D"]),
    "LE": (70, ["B", "C", "D"]),
}


def parse_line(line: str, line_num: int) -> dict | None:
    """Разбирает одну строку исходного кода в промежуточное представление."""
    clean = line.split(";")[0].split("#")[0].strip()
    if not clean:
        return None

    parts = clean.split(maxsplit=1)
    mnemonic = parts[0].upper()
    if mnemonic not in MNEMONICS:
        raise ValueError(f"Строка {line_num}: неизвестная команда '{mnemonic}'")

    opcode, fields = MNEMONICS[mnemonic]
    raw_args = parts[1].split(",") if len(parts) > 1 else []
    args = [arg.strip() for arg in raw_args if arg.strip()]

    if len(args) != len(fields):
        raise ValueError(
            f"Строка {line_num}: ожидалось {len(fields)} аргум., "
            f"получено {len(args)}"
        )

    instruction = {"A": opcode}
    for field_name, arg_val in zip(fields, args):
        try:
            instruction[field_name] = int(arg_val, 0)
        except ValueError as err:
            raise ValueError(
                f"Строка {line_num}: неверное число '{arg_val}'"
            ) from err

    return instruction


def assemble_text(source_text: str) -> list[dict]:
    """Преобразует текст программы в список инструкций (IR)."""
    instructions = []
    for idx, line in enumerate(source_text.splitlines(), start=1):
        parsed = parse_line(line, idx)
        if parsed is not None:
            instructions.append(parsed)
    return instructions


def format_ir(instructions: list[dict]) -> str:
    """Форматирует промежуточное представление для вывода на экран."""
    lines = []
    for instr in instructions:
        fields_str = ", ".join(f"{k}={v}" for k, v in instr.items())
        lines.append(f"({fields_str})")
    return "\n".join(lines)


def main() -> None:
    """Точка входа CLI-приложения ассемблера."""
    parser = argparse.ArgumentParser(description="Ассемблер УВМ (Вариант 9)")
    parser.add_argument("source", help="Путь к исходному файлу (.asm)")
    parser.add_argument("output", help="Путь к выходному двоичному файлу")
    parser.add_argument(
        "--test", action="store_true", help="Включить режим тестирования"
    )
    args = parser.parse_args()

    try:
        with open(args.source, "r", encoding="utf-8") as file:
            source_code = file.read()
        ir = assemble_text(source_code)
    except (OSError, ValueError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        sys.exit(1)

    if args.test:
        print(format_ir(ir))


if __name__ == "__main__":
    main()
