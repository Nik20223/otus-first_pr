"""
Модуль для вычисления среднего арифметического списка чисел.
"""


def calculate_average(nums):
    """
        Вычисляет среднее арифметическое элементов списка.

        Параметры:
        nums (list): Список чисел (int или float).

        Возвращает:
        float: Среднее значение.
        """
    total = sum(nums)
    count = len(nums)
    average = total / count
    return average


numbers = [10, 15, 20]
result = calculate_average(numbers)
print("The average is:", result)