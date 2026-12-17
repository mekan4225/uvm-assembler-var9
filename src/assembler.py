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


def encode_instruction(instr: dict) -> bytes:
    """Кодирует одну инструкцию IR в машинный код (little-endian)."""
    opcode = instr["A"]
    if opcode == 33:  # LOAD_CONST: A(0..6), B(7..17), C(18..22) -> 3 байта
        val = (
            (opcode & 0x7F)
            | ((instr["B"] & 0x7FF) << 7)
            | ((instr["C"] & 0x1F) << 18)
        )
        return val.to_bytes(3, byteorder="little")

    if opcode == 36:  # READ_MEM: A(0..6), B(7..11), C(12..16) -> 3 байта
        val = (
            (opcode & 0x7F)
            | ((instr["B"] & 0x1F) << 7)
            | ((instr["C"] & 0x1F) << 12)
        )
        return val.to_bytes(3, byteorder="little")

    if opcode == 6:  # WRITE_MEM: A(0..6), B(7..11), C(12..25), D(26..30) -> 4 байта
        val = (
            (opcode & 0x7F)
            | ((instr["B"] & 0x1F) << 7)
            | ((instr["C"] & 0x3FFF) << 12)
            | ((instr["D"] & 0x1F) << 26)
        )
        return val.to_bytes(4, byteorder="little")

    if opcode == 70:  # LE: A(0..6), B(7..20), C(21..25), D(26..30) -> 4 байта
        val = (
            (opcode & 0x7F)
            | ((instr["B"] & 0x3FFF) << 7)
            | ((instr["C"] & 0x1F) << 21)
            | ((instr["D"] & 0x1F) << 26)
        )
        return val.to_bytes(4, byteorder="little")

    raise ValueError(f"Неизвестный код операции: {opcode}")


def encode_program(instructions: list[dict]) -> list[bytes]:
    """Кодирует список инструкций IR в список байтовых последовательностей."""
    return [encode_instruction(instr) for instr in instructions]


def format_bytes(encoded_list: list[bytes]) -> str:
    """Форматирует байты команд в шестнадцатеричном виде."""
    lines = []
    for chunk in encoded_list:
        hex_str = ", ".join(f"0x{byte:02X}" for byte in chunk)
        lines.append(hex_str)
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
        encoded = encode_program(ir)
        binary_data = b"".join(encoded)
        with open(args.output, "wb") as out_file:
            out_file.write(binary_data)
    except (OSError, ValueError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        sys.exit(1)

    print(f"Ассемблировано команд: {len(ir)}")
    if args.test:
        print(format_bytes(encoded))


if __name__ == "__main__":
    main()
