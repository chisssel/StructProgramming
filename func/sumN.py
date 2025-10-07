def sum_numbers():
    try:
        n = int(input("Введите число N: "))

        # Проверка на отрицательное число
        if int(n) < 1:
            return "Ошибка: число должно быть положительным"

        sum = 0
        print(f"Вычисляем сумму нечётных чисел от 1 до {n}:")

        for i in range(1, n + 1):
            if i % 2 != 0:
                print("sum + i = ", sum, " + ", i, " = ", sum + i)
                sum += i

        return f"Итоговая сумма: {sum}"

    except ValueError:
        return "Ошибка: введите целое число"