"""Определения архитектуры набора команд (ISA)."""

CMD_SIZE = 5
SHIFT = 6
MASK_OP = 0x3F

OP_LOAD_CONST = 40
OP_READ_MEM = 6
OP_WRITE_MEM = 9
OP_POW = 62

def pack_command(opcode: int, operand: int = 0) -> bytes:
    """Упаковывает опкод и операнд в 5 байт (Little Endian)."""
    cmd_int = (operand << SHIFT) | (opcode & MASK_OP)
    return cmd_int.to_bytes(CMD_SIZE, byteorder='little')

def unpack_command(data: bytes) -> tuple:
    """Распаковывает 5 байт в кортеж (opcode, operand)."""
    cmd_int = int.from_bytes(data, byteorder='little')
    opcode = cmd_int & MASK_OP
    operand = cmd_int >> SHIFT
    return opcode, operand


