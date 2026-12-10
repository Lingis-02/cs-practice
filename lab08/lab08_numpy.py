import numpy as np

print("*"*50)
print("Задание 1. Создание векторов и матриц")
print("*"*50)

hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)

print("hours:", hours)
print("shape:", hours.shape)
print("ndim:", hours.ndim)
print("size:", hours.size)
print("dtype:", hours.dtype)

print("line:", line)
print("zeros:", zeros)
print("unknown_table:\n", unknown_table)
print("identity:\n", identity)

print("*"*50)
print("Задание 2. Индексы и срезы в векторе")
print("*"*50)

print("третий элемент:", hours[2])
print("последний элемент:", hours[-1])
print("индексы 2–5:", hours[2:6])
print("каждый второй:", hours[::2])
print("в обратном порядке:", hours[::-1])

print("*"*50)
print("Задание 3. Строки и столбцы таблицы")
print("*"*50)

temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print("shape:", temperatures.shape)
print("ndim:", temperatures.ndim)
print("size:", temperatures.size)
print("вторая строка, третий столбец:", temperatures[1, 2])
print("первая строка:", temperatures[0])
print("последний столбец:", temperatures[:, -1])
print("первые две строки без первого столбца:\n", temperatures[:2, 1:])
print("центральный фрагмент 2×2:\n", temperatures[:2, 1:3])

