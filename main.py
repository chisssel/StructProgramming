from func import sumN
from func import calc
from func import revers
from func import graph
from func import serializ

def main():
    while True:
        print("=" * 50)
        print("Выберите задачу для решения:")
        print("1. Сумма всех нечётных чисел до N")
        print("2. Калькулятор")
        print("3. Перевернуть строку")
        print("4. Построить график y=x^2 с matplotlib")
        print("5. Сериализация данных в JSON")
        print("6. Выйти")
        print("=" * 50)

        choice = input("Введите номер задачи (1-5): ")

        if choice == "1":
            print("\nЗадача 1: Сумма всех нечётных чисел")
            result = sumN.sum_numbers()
            print("Сумма всех нечетных чисел: ", result)

        elif choice == "2":
            print("\nЗадача 2: Калькулятор")
            result = calc.calculator()
            print(result)

        elif choice == "3":
             print("\nЗадача 3: Перевернуть строку")
             result = revers.reverse_string()
             print("Перевернутая строка:", result)

        elif choice == "4":
             print("\nЗадача 4: Построение графика y=x^2")
             result = graph.plot_graph()
             print(result)

        elif choice == "5":
             print("\nЗадача 5: Сериализация данных в JSON")
             result = serializ.json_serialization()
             print(result)

        elif choice == "6":
            print("\nВыход из программы...")
            print("До свидания!")
            break

        else:
             print("Неверный выбор! Пожалуйста, введите число от 1 до 5.")


if __name__ == "__main__":
    main()