"""Тесты для интерпретатора."""
import unittest
from src.interpreter import VirtualMachine
from src.isa import pack_command, OP_LOAD_CONST, OP_POW

class TestInterpreter(unittest.TestCase):
    """Проверка логики УВМ."""
    def test_pow_operation(self):
        """Проверка операции возведения в степень."""
        # LC 2, LC 3, LC 100, POW -> mem[100] = 2^3 = 8
        code = (pack_command(OP_LOAD_CONST, 2) + 
                pack_command(OP_LOAD_CONST, 3) + 
                pack_command(OP_LOAD_CONST, 100) + 
                pack_command(OP_POW))
        vm = VirtualMachine()
        vm.execute(code)
        self.assertEqual(vm.memory[100], 8)