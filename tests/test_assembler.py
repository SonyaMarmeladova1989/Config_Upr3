"""Тесты для модуля ассемблера."""
import unittest
from src.isa import pack_command, OP_LOAD_CONST

class TestAssembler(unittest.TestCase):
    """Проверка кодирования команд."""
    def test_load_const(self):
        """Тест упаковки константы (A=40, B=886)."""
        expected = bytes([0xA8, 0xDD, 0x00, 0x00, 0x00])
        self.assertEqual(pack_command(OP_LOAD_CONST, 886), expected)