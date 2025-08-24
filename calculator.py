import re
from decimal import Decimal, InvalidOperation

def add(a: Decimal, b: Decimal) -> Decimal:
    return a + b

def subtract(a: Decimal, b: Decimal) -> Decimal:
    return a - b

def multiply(a: Decimal, b: Decimal) -> Decimal:
    return a * b

def divide(a: Decimal, b: Decimal) -> Decimal:
    if b == 0:
        raise ZeroDivisionError("Деление на ноль невозможно")
    return a / b

def main():
    print("=== Калькулятор Code Craft ===")
    print("Введите: число1 операция число2.\n")
    pattern = r'^\s*([+-]?\d+(?:\.\d+)?)\s*([\+\-\*/])\s*([+-]?\d+(?:\.\d+)?)\s*$'

    while True:
        line = input(">>> ").strip()
        if line.lower() in ("z", "w"):
            print("Завершение работы калькулятора.")
            break

        match = re.match(pattern, line)
        if not match:
            print("Неверный формат. Пример: 1+2 или 12.5 * 3.4\n")
            continue

        a_str, op, b_str = match.groups()
        try:
            a, b = Decimal(a_str), Decimal(b_str)
            if op == "+":      result = add(a, b)
            elif op == "-":    result = subtract(a, b)
            elif op == "*":    result = multiply(a, b)
            else:              result = divide(a, b)

            print(f"Результат: {result}\n")

        except InvalidOperation:
            print("Ошибка чисел. Введите корректные значения.\n")
        except ZeroDivisionError as e:
            print(f"{e}\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nЗавершение работы калькулятора.")