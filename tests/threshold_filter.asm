; Пример 3: проверка превышения порога 100 для показаний [80, 100, 150, 99]
LOAD_CONST 600, 1     ; R1 = 600 (порог)
LOAD_CONST 100, 2
WRITE_MEM 1, 0, 2     ; mem[600] = 100

LOAD_CONST 80, 3
LE 0, 3, 1
WRITE_MEM 1, 1, 3     ; mem[601] = 1

LOAD_CONST 100, 3
LE 0, 3, 1
WRITE_MEM 1, 2, 3     ; mem[602] = 1

LOAD_CONST 150, 3
LE 0, 3, 1
WRITE_MEM 1, 3, 3     ; mem[603] = 0

LOAD_CONST 99, 3
LE 0, 3, 1
WRITE_MEM 1, 4, 3     ; mem[604] = 1
