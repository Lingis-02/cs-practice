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

print("*"*50)
print("Задание 4. Прямоугольные срезы — 0,3 балла")
print("*"*50)

matrix = np.arange(1, 26).reshape(5, 5)

first_three = matrix[:3]
print("первые три строки:\n", first_three, "\nshape:", first_three.shape)

last_two = matrix[-2:]
print("последние две строки:\n", last_two, "\nshape:", last_two.shape)

first_two_cols = matrix[:, :2]
print("первые два столбца:\n", first_two_cols, "\nshape:", first_two_cols.shape)

middle = matrix[1:4, 2:5]
print("строки 1–3, столбцы 2–4:\n", middle, "\nshape:", middle.shape)

corner = matrix[-2:, -2:]
print("угловой блок 2×2:\n", corner, "\nshape:", corner.shape)

print("*"*50)
print("Задание 5. Изменение массива с помощью срезов")
print("*"*50)

vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0

small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9

changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[1::2] = -1

print("changed_hours:", changed_hours)
print("исходный hours:", hours)

changed_matrix = matrix.copy()
changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100

print("changed_matrix:\n", changed_matrix)
print("исходная matrix:\n", matrix)

print("*"*50)
print("Задание 6. Изменение формы")
print("*"*50)

numbers = np.arange(12)
table = numbers.reshape(3, 4)
transposed = table.T

print("numbers.shape:", numbers.shape)       # (12,)
print("table.shape:", table.shape)           # (3,4)
print("transposed.shape:", transposed.shape) # (4,3)

#reshape(3,4) работает, потому что 3*4=12, т.е. столько же элементов, сколько в numbers
#при том при reshape(5,3) вызовет ошибку, т.к. 5*3=15!=12: нельзя разложить 12 элементов на имеющиеся 15 ячеек