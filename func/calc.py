import math

def calculator():
    print("=== Калькулятор ===")
    print("Доступные операции: +, -, *, /, //, %, **, sqrt")

    expression = input("Введите выражение (например: 2 + 3 или sqrt 16): ")

    if expression.startswith('sqrt'):
        num = float(expression.split()[1])
        if num < 0:
            return "Ошибка: нельзя извлечь корень из отрицательного числа"
        return f"√{num} = {math.sqrt(num)}"
    else:
        parts = expression.replace(' ', '').replace('+', ' + ').replace('-', ' - ').replace('*', ' * ').replace('/',' / ').replace('//', ' // ').replace('%', ' % ').replace('**', ' ** ').split()

        if len(parts) != 3:
            return "Ошибка: неверный формат выражения"

        num1 = float(parts[0])
        operator = parts[1]
        num2 = float(parts[2])

        if operator == '+':
            result = num1 + num2
        elif operator == '-':
            result = num1 - num2
        elif operator == '*':
            result = num1 * num2
        elif operator == '/':
            if num2 == 0:
                return "Ошибка: деление на ноль"
            result = num1 / num2
        elif operator == '//':
            if num2 == 0:
                return "Ошибка: деление на ноль"
            result = num1 // num2
        elif operator == '%':
            if num2 == 0:
                return "Ошибка: деление на ноль"
            result = num1 % num2
        elif operator == '**':
            result = num1 ** num2
        else:
            return "Ошибка: неизвестная операция"

        return f"{expression} = {result}"