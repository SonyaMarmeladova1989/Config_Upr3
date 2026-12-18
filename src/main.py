"""Точка входа CLI приложения."""
import argparse
from src.assembler import assemble
from src.interpreter import VirtualMachine

def main():
    """Парсит аргументы командной строки и запускает модули."""
    parser = argparse.ArgumentParser(description="УВМ Вариант 16")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Парсер для ассемблера
    asm_parser = subparsers.add_parser("assemble")
    asm_parser.add_argument("input_file", help="Путь к файлу asm")
    asm_parser.add_argument("output_file", help="Путь к бинарному файлу")
    asm_parser.add_argument("--test", action="store_true", 
                            help="Режим тестирования")

    # Парсер для интерпретатора
    inter_parser = subparsers.add_parser("interpret")
    inter_parser.add_argument("bin_file", help="Путь к бинарному файлу")
    inter_parser.add_argument("dump_file", help="Путь к CSV файлу дампа")
    inter_parser.add_argument("start_addr", type=int, help="Начало дампа")
    inter_parser.add_argument("end_addr", type=int, help="Конец дампа")

    args = parser.parse_args()

    if args.command == "assemble":
        assemble(args.input_file, args.output_file, args.test)
    elif args.command == "interpret":
        with open(args.bin_file, "rb") as f:
            code = f.read()
        vm = VirtualMachine()
        vm.execute(code)
        vm.dump_memory(args.start_addr, args.end_addr, args.dump_file)
        print("Выполнение завершено. Дамп сохранен.")

if __name__ == "__main__":
    main()