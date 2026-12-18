"""Модуль ассемблера для УВМ."""
from src.isa import (
    OP_LOAD_CONST, OP_READ_MEM, OP_WRITE_MEM, OP_POW,
    pack_command
)

def parse_operand(parts: list, idx: int) -> int:
    """Извлекает числовой операнд из списка частей строки."""
    if len(parts) <= idx:
        raise ValueError("Отсутствует операнд")
    return int(parts[idx], 0)

def assemble_line(line: str) -> tuple:
    """Парсит одну строку ассемблера в (opcode, operand)."""
    parts = line.strip().split()
    if not parts or line.startswith("#"):
        return None, None

    cmd = parts[0].lower()
    operand = 0

    if cmd == "load_const":
        opcode = OP_LOAD_CONST
        operand = parse_operand(parts, 1)
    elif cmd == "read_mem":
        opcode = OP_READ_MEM
        operand = parse_operand(parts, 1)
    elif cmd == "write_mem":
        opcode = OP_WRITE_MEM
        operand = parse_operand(parts, 1)
    elif cmd == "pow":
        opcode = OP_POW
    else:
        raise ValueError(f"Неизвестная команда: {cmd}")

    return opcode, operand

def assemble(input_path: str, output_path: str, test_mode: bool):
    """Транслирует asm файл в бинарный и сохраняет результат."""
    machine_code = []
    
    with open(input_path, 'r', encoding='utf-8') as f:
        for line in f:
            opcode, operand = assemble_line(line)
            if opcode is not None:
                if test_mode:
                    print(f"A={opcode}, B={operand}")
                machine_code.extend(pack_command(opcode, operand))

    with open(output_path, 'wb') as f:
        f.write(bytes(machine_code))
    
    print(f"Ассемблировано команд: {len(machine_code) // 5}")
    
    if test_mode:
        hex_str = ", ".join(f"0x{b:02X}" for b in machine_code)
        print(hex_str)

