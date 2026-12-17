@echo off
python src/assembler.py tests/vector_le.asm vector_le.bin
python src/interpreter.py vector_le.bin dump.json 400:407
type dump.json
