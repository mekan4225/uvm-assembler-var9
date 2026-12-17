; Главная задача Этапа 5 (Вариант 9):
; Поэлементное сравнение (элемент <= 345) над вектором длины 7.
; Число 345 хранится в mem[399].
; Вектор размещён по адресам 400..406: [100, 345, 500, 344, 346, 0, 1024]
; Ожидаемый результат в mem[400..406]: [1, 1, 0, 1, 0, 1, 0]

LOAD_CONST 399, 1     ; R1 = 399 (опорный адрес)
LOAD_CONST 345, 2
WRITE_MEM 1, 0, 2     ; mem[399] = 345

; Инициализация вектора длины 7 по адресам 400..406
LOAD_CONST 100, 2
WRITE_MEM 1, 1, 2     ; mem[400] = 100
LOAD_CONST 345, 2
WRITE_MEM 1, 2, 2     ; mem[401] = 345
LOAD_CONST 500, 2
WRITE_MEM 1, 3, 2     ; mem[402] = 500
LOAD_CONST 344, 2
WRITE_MEM 1, 4, 2     ; mem[403] = 344
LOAD_CONST 346, 2
WRITE_MEM 1, 5, 2     ; mem[404] = 346
LOAD_CONST 0, 2
WRITE_MEM 1, 6, 2     ; mem[405] = 0
LOAD_CONST 1024, 2
WRITE_MEM 1, 7, 2     ; mem[406] = 1024

; Поэлементное сравнение (mem[400..406] <= mem[399]) и перезапись вектора
LOAD_CONST 400, 4
READ_MEM 4, 3         ; R3 = mem[400] (100)
LE 0, 3, 1            ; R3 = (100 <= 345) -> 1
WRITE_MEM 1, 1, 3     ; mem[400] = 1

LOAD_CONST 401, 4
READ_MEM 4, 3         ; R3 = mem[401] (345)
LE 0, 3, 1            ; R3 = (345 <= 345) -> 1
WRITE_MEM 1, 2, 3     ; mem[401] = 1

LOAD_CONST 402, 4
READ_MEM 4, 3         ; R3 = mem[402] (500)
LE 0, 3, 1            ; R3 = (500 <= 345) -> 0
WRITE_MEM 1, 3, 3     ; mem[402] = 0

LOAD_CONST 403, 4
READ_MEM 4, 3         ; R3 = mem[403] (344)
LE 0, 3, 1            ; R3 = (344 <= 345) -> 1
WRITE_MEM 1, 4, 3     ; mem[403] = 1

LOAD_CONST 404, 4
READ_MEM 4, 3         ; R3 = mem[404] (346)
LE 0, 3, 1            ; R3 = (346 <= 345) -> 0
WRITE_MEM 1, 5, 3     ; mem[404] = 0

LOAD_CONST 405, 4
READ_MEM 4, 3         ; R3 = mem[405] (0)
LE 0, 3, 1            ; R3 = (0 <= 345) -> 1
WRITE_MEM 1, 6, 3     ; mem[405] = 1

LOAD_CONST 406, 4
READ_MEM 4, 3         ; R3 = mem[406] (1024)
LE 0, 3, 1            ; R3 = (1024 <= 345) -> 0
WRITE_MEM 1, 7, 3     ; mem[406] = 0
