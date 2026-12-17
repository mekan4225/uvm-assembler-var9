"""Интерпретатор для учебной виртуальной машины (Вариант 9)."""

import argparse
import json
import sys

MEMORY_SIZE = 65536
REGISTERS_COUNT = 64
RANGE_PARTS_COUNT = 2

OP_LOAD_CONST = 33
OP_READ_MEM = 36
OP_WRITE_MEM = 6
OP_LE = 70


def parse_range(range_str: str) -> tuple[int, int]:
    """Разбирает строку диапазона адресов вида 'start:end'."""
    parts = range_str.split(":")
    if len(parts) != RANGE_PARTS_COUNT:
        raise ValueError("Диапазон памяти должен быть в формате 'start:end'")
    start, end = int(parts[0], 0), int(parts[1], 0)
    if start < 0 or end > MEMORY_SIZE or start >= end:
        raise ValueError(f"Некорректный диапазон памяти: {start}:{end}")
    return start, end


class UVMInterpreter:
    """Виртуальная машина с регистровой архитектурой (Вариант 9)."""

    def __init__(self) -> None:
        self.memory = [0] * MEMORY_SIZE
        self.registers = [0] * REGISTERS_COUNT
        self.pc = 0
        self.program_end = 0

    def load_program(self, binary_data: bytes) -> None:
        """Загружает байт-код программы в начало памяти команд и данных."""
        if len(binary_data) > MEMORY_SIZE:
            raise ValueError("Размер программы превышает объём памяти УВМ")
        for idx, byte in enumerate(binary_data):
            self.memory[idx] = byte
        self.program_end = len(binary_data)

    def _read_word(self, size: int) -> int:
        """Считывает заданное число байт из памяти по текущему PC."""
        chunk = bytes(self.memory[self.pc : self.pc + size])
        self.pc += size
        return int.from_bytes(chunk, byteorder="little")

    def step(self) -> bool:
        """Выполняет одну инструкцию. Возвращает False при конце программы."""
        if self.pc >= self.program_end:
            return False

        opcode = self.memory[self.pc] & 0x7F
        if opcode == OP_LOAD_CONST:
            word = self._read_word(3)
            const_val = (word >> 7) & 0x7FF
            reg_c = (word >> 18) & 0x1F
            self.registers[reg_c] = const_val
        elif opcode == OP_READ_MEM:
            word = self._read_word(3)
            reg_b = (word >> 7) & 0x1F
            reg_c = (word >> 12) & 0x1F
            addr = self.registers[reg_b]
            self.registers[reg_c] = self.memory[addr]
        elif opcode == OP_WRITE_MEM:
            word = self._read_word(4)
            reg_b = (word >> 7) & 0x1F
            offset_c = (word >> 12) & 0x3FFF
            reg_d = (word >> 26) & 0x1F
            addr = self.registers[reg_b] + offset_c
            self.memory[addr] = self.registers[reg_d]
        elif opcode == OP_LE:
            word = self._read_word(4)
            offset_b = (word >> 7) & 0x3FFF
            reg_c = (word >> 21) & 0x1F
            reg_d = (word >> 26) & 0x1F
            addr = self.registers[reg_d] + offset_b
            self.registers[reg_c] = int(
                self.registers[reg_c] <= self.memory[addr]
            )
        else:
            raise RuntimeError(f"Неизвестный опкод: {opcode}")

        return True

    def run(self) -> None:
        """Запускает цикл выполнения программы до конца."""
        while self.step():
            pass


def main() -> None:
    """Точка входа CLI-приложения интерпретатора."""
    parser = argparse.ArgumentParser(
        description="Интерпретатор УВМ (Вариант 9)"
    )
    parser.add_argument("binary", help="Путь к двоичному файлу программы")
    parser.add_argument("dump", help="Путь к выходному JSON-файлу дампа")
    parser.add_argument("mem_range", help="Диапазон адресов памяти (start:end)")
    args = parser.parse_args()

    try:
        start, end = parse_range(args.mem_range)
        with open(args.binary, "rb") as bin_file:
            program_bytes = bin_file.read()

        vm = UVMInterpreter()
        vm.load_program(program_bytes)
        vm.run()

        dump_data = {
            f"0x{addr:04X}": vm.memory[addr] for addr in range(start, end)
        }
        with open(args.dump, "w", encoding="utf-8") as json_file:
            json.dump(dump_data, json_file, indent=2, ensure_ascii=False)
    except (OSError, ValueError, RuntimeError, IndexError) as error:
        print(f"Ошибка выполнения: {error}", file=sys.stderr)
        sys.exit(1)

    print(
        f"Выполнение завершено. Дамп памяти [{start}:{end}] "
        f"сохранён в {args.dump}"
    )


if __name__ == "__main__":
    main()
