
import numpy as np

# Задание 1
numbers = [3, 7, 1, 9, 4]
arr = np.array(numbers)
print(type(arr))     # <class 'numpy.ndarray'>
print(arr.shape)     # (5,)
print(arr.size)      # 5
print(arr)           # [3 7 1 9 4]

# Задание 2
celsius = np.array([0, 10, 20, 30, 40])
fahrenheit = celsius * 9 / 5 + 32
print(celsius, '\n', fahrenheit)

# Задание 3
times = np.array([120, 95, 88, 102, 77, 110, 85])
print(np.mean(times))      # Среднее время
print(np.max(times))       # Максимум
print(np.min(times))       # Минимум
print(np.std(times))       # Стандартное отклонение
print(np.sum(times))       # Сумма

# Задание 4
weights = np.array([[0.1, 0.2, 0.3], [0.4, 0.5, 0.6], [0.7, 0.8, 0.9]])
print(weights)
print(weights[0, :])      # Первая строка
print(weights[:, -1])     # Последний столбец
print(weights[1, 2])      # Элемент [1][2]

# Задание 5
randoms = np.random.randint(1, 101, size=100)
mask = randoms > 50
big = randoms[mask]
print(randoms.size)
print(big.size)
print(big)

# Задание 6
grades = np.array([[5, 4, 3],
                   [4, 4, 5],
                   [3, 5, 5],
                   [4, 3, 4],
                   [5, 5, 4]])
by_student = grades.mean(axis=1)   # Средний балл каждого студента
by_subject = grades.mean(axis=0)   # Средний балл по каждому предмету
print(by_student)
print(by_subject)
