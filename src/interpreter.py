"""Модуль интерпретатора УВМ."""
import csv
from src.isa import (
    OP_LOAD_CONST, OP_READ_MEM, OP_WRITE_MEM, OP_POW,
    unpack_command
)

class VirtualMachine:
    """Виртуальная машина с объединенной памятью и стеком."""
    def __init__(self):
        self.memory = {}
        self.stack = []
        self.pc = 0

    def execute(self, program: bytes):
        """Выполняет программу до конца."""
        while self.pc < len(program):
            chunk = program[self.pc:self.pc + 5]
            opcode, operand = unpack_command(chunk)
            self.pc += 5
            self._execute_instruction(opcode, operand)

    def _execute_instruction(self, opcode: int, operand: int):
        """Выполняет одну инструкцию."""
        if opcode == OP_LOAD_CONST:
            self.stack.append(operand)
        elif opcode == OP_READ_MEM:
            self.stack.append(self.memory.get(operand, 0))
        elif opcode == OP_WRITE_MEM:
            addr = self.stack.pop()
            val = self.stack.pop()
            self.memory[addr + operand] = val
        elif opcode == OP_POW:
            addr = self.stack.pop()
            op2 = self.stack.pop()
            op1 = self.stack.pop()
            self.memory[addr] = op1 ** op2
        else:
            raise ValueError(f"Неизвестный опкод: {opcode}")

    def dump_memory(self, start: int, end: int, output_csv: str):
        """Сохраняет дамп памяти в формате CSV."""
        with open(output_csv, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["Address", "Value"])
            for addr in range(start, end + 1):
                if addr in self.memory:
                    writer.writerow([addr, self.memory[addr]])