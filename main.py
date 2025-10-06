import math

def sum_numbers():
    n = int(input("Введите число N: "))
    sum = 0
    for i in range(1,n+1):
        if i % 2 != 0:
            sum += i
    return sum


def calculator():
    print("=== Калькулятор ===")
    print("Доступные операции: +, -, *, /, //, %, **, sqrt")

    try:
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

    except ValueError:
        return "Ошибка: неверный формат чисел"
    except Exception as e:
        return f"Ошибка: {str(e)}"




def main():
    print("=" * 50)
    print("Выберите задачу для решения:")
    print("1. Сумма всех нечётных чисел до N")
    print("2. Калькулятор")
    print("3. Перевернуть строку")
    print("4. Построить график y=x^2 с matplotlib")
    print("5. Сериализация данных в JSON")
    print("=" * 50)

    choice = input("Введите номер задачи (1-5): ")

    if choice == "1":
        print("\nЗадача 1: Сумма всех нечётных чисел")
        result = sum_numbers()
        print("Сумма всех нечетных чисел: ", result)

    elif choice == "2":
        print("\nЗадача 2: Калькулятор")
        result = calculator()
        print(result)
    #
    # elif choice == "3":
    #     print("\nЗадача 3: Перевернуть строку")
    #     result = reverse_string()
    #     print("Перевернутая строка:", result)
    #
    # elif choice == "4":
    #     print("\nЗадача 4: Построение графика y=x^2")
    #     result = plot_graph()
    #     print(result)
    #
    # elif choice == "5":
    #     print("\nЗадача 5: Сериализация данных в JSON")
    #     result = json_serialization()
    #     print(result)
    #
    # else:
    #     print("Неверный выбор! Пожалуйста, введите число от 1 до 5.")


if __name__ == "__main__":
    main()