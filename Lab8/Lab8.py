import turtle
import random
# Задание 1

# num = list(range(1, 101))

# for i in range(100):
#     print(f"{num[i]:3}", end=' ')
#     if (i + 1) % 10 == 0:
#         print()

# Задание 2

# num = list(range(1, 101))

# evenSum = sum(num[1::2])     
# oddSum = sum(num[0::2])       
# d5Sum = sum(num[4::5]) 

# print("Сумма четных чисел:", evenSum)
# print("Сумма нечетных чисел:", oddSum)
# print("Сумма чисел, делящихся на 5:", d5Sum)

# Задание 3
# matrix = []

# for i in range(10):
#     row = []
#     for j in range(10):
#         row.append(i * 10 + j + 1)
#     matrix.append(row)

# for i in range(10):
#     for j in range(10):
#         print(f"{matrix[i][j]: 4}", end=' ')
#     print()

# mainSum = 0
# secondarySum = 0

# for i in range(10):
#     mainSum += matrix[i][i]
#     secondarySum += matrix[i][9 - i]

# print("Сумма главной диагонали:", mainSum)
# print("Сумма побочной диагонали:", secondarySum)

# Задание 4
# subjects = {'Практикум по инженерной документации': 'Плисенко О. А.',
#             'Введение в инженерную деятельность':'Онищенко С. В.',
#             'Практикум по основам программирования': 'Онищенко С. В.',
#             'Картина мира: Техника': 'Теплоухов С. В.'}

# for subjects, teacher in subjects.items():
#     print(subjects, "-", teacher)

# Задание 5
# weekdays = {'1': 'Понедельник',
#             '2': 'Вторник',
#             '3': 'Среда',
#             '4': 'Четверг',
#             '5': 'Пятница',
#             '6': 'Суббота',
#             '7': 'Воскресенье'}

# A = str(input("Введите день недели: "))

# if A in weekdays:
#     print(weekdays [A])
# else: 
#     print("Такого дня недели нет")
    
# Задание 6
# engRus = {
#     "cat": "кот",
#     "dog": "собака",
#     "book": "книга",
#     "sun": "солнце",
#     "water": "вода",
#     "crowd": "толпа"
# }

# rusEng = {}

# for eng in engRus:
#     rus = engRus[eng]
#     if rus not in rusEng:
#         rusEng[rus] = eng
#     else:
#         rusEng[rus] = rusEng[rus] + ", " + eng

# print("Англо-русский словарь:")
# for eng in engRus:
#     print(eng, "-", engRus[eng])

# print("\nРусско-английский словарь:")
# for rus in rusEng:
#     print(rus, "-", rusEng[rus])

# Задание 7
# students = {
#     1: {"name": "Анна В.", "average": 4.5},
#     2: {"name": "Сергей Е.", "average": 3.8},
#     3: {"name": "Мария К.", "average": 4.9},
#     4: {"name": "Дмитрий А.", "average": 4.2},
#     5: {"name": "Дмитрий Б.", "average": 3.2},
# }

# total = 0

# for studentId in students:
#     total += students[studentId]["average"]

# groupAverage = total / len(students)
# print("Средний балл группы:", groupAverage)

# print("Студенты выше среднего:")

# for studentId in students:
#     if students[studentId]["average"] > groupAverage:
#         print(students[studentId]["name"])
        
# Задание 8


# products = {
#     1: {"name": "Молоко", "quantity": 10, "price": 55.0},
#     2: {"name": "Хлеб", "quantity": 20, "price": 35.0},
#     3: {"name": "Яблоки", "quantity": 15, "price": 80.0},
#     4: {"name": "Сыр", "quantity": 5, "price": 250.0},
# }

# def printProducts():
#     print(f"{'ID':<3} {'Название':<10} {'Количество':<10} {'Цена':<6}")
#     for productId, productInfo in products.items():
#         print(f"{productId:<3} {productInfo['name']:<10} {productInfo['quantity']:<10} {productInfo['price']:<6}")

# print("Текущие товары:")
# printProducts()

# while True:
#     try:
#         productId = int(input("\nВведите ID товара для изменения (0 для выхода): "))
#     except ValueError:
#         print("Ошибка: введите число.")
#         continue

#     if productId == 0:
#         break

#     if productId not in products:
#         print("Товар с таким ID не найден.")
#         continue

#     try:
#         newQuantity = int(input(f"Введите новое количество для '{products[productId]['name']}': "))
#     except ValueError:
#         print("Ошибка: количество должно быть числом.")
#         continue

#     products[productId]['quantity'] = newQuantity
#     print(f"Количество для '{products[productId]['name']}' обновлено.")

# print("\nОбновленные товары:")
# printProducts()


# Задание 9

# def drawSquares():
#     t = turtle.Turtle()
#     t.speed(1)
    
#     colors = [ 'blue', 'yellow', 'green', 'red']
#     for i in range(4):
#         t.pencolor(colors[i])
#         for _ in range(4):
#             t.forward(100)
#             t.right(90)
#         t.right(90)
#     turtle.done()
# drawSquares()

# Задание 10


# def drawS(t):
#     for _ in range(4):
#         t.forward(100)
#         t.right(90)

# def drawRect(t):
#     for _ in range(2):
#         t.forward(150)
#         t.right(90)
#         t.forward(80)
#         t.right(90)

# def drawT(t):
#     for _ in range(3):
#         t.forward(100)
#         t.right(120)

# def drawRhombus(t):
#     for _ in range(2):
#         t.forward(100)
#         t.right(60)
#         t.forward(100)
#         t.right(120)

# def drawCircle(t):
#     t.circle(50)

# figures = []

# while True:
#     name = input("Введите фигуру или 0 для выхода: ")
#     if name == "0":
#         break
#     figures.append(name.lower())

# t = turtle.Turtle()
# t.speed(2)

# for figure in figures:
#     if figure == "квадрат":
#         drawS(t)
#     elif figure == "прямоугольник":
#         drawRect(t)
#     elif figure == "треугольник":
#         drawT(t)
#     elif figure == "ромб":
#         drawRhombus(t)
#     elif figure == "круг":
#         drawCircle(t)
#     else:
#         print(f"Фигуры '{figure}' нет")
#         continue  

#     t.penup()
#     t.forward(200)
#     t.pendown()

# turtle.done()
# Задание 11

# ranks = ["6", "7", "8", "9", "10", "Валет", "Дама", "Король", "Туз"]
# suits = ["червей", "бубен", "треф", "пик"]
# print(f"Случайная карта: {random.choice(ranks)} {random.choice(suits)}")

# Задание 12
# digitToWord = {
#     '0': 'zero',
#     '1': 'one',
#     '2': 'two',
#     '3': 'three',
#     '4': 'four',
#     '5': 'five',
#     '6': 'six',
#     '7': 'seven',
#     '8': 'eight',
#     '9': 'nine'
# }

# num = input("Введите число: ")

# if not num.isdigit():
#     print("Ошибка: введите число")
# else:
#     words = ' '.join(digitToWord[ch] for ch in num)
#     print(f"{num} - {words}")

# Задание 13

# pets = [
#     ('Hatiko', 'Parker', 'Wilson', 50),
#     ('Rusty', 'Josh', 'King', 25),
#     ('Fido', 'John', 'Smith', 28),
#     ('Butch', 'Jake', 'Smirnoff', 18),
#     ('Odi', 'Emma', 'Wright', 18),
#     ('Balto', 'Josh', 'King', 25),
#     ('Barry', 'Josh', 'King', 25),
#     ('Snape', 'Hannah', 'Taylor', 40),
#     ('Horry', 'Martha', 'Robinson', 73),
#     ('Giro', 'Alex', 'Martinez', 65),
#     ('Zooma', 'Simon', 'Nevel', 32),
#     ('Lassie', 'Josh', 'King', 25),
#     ('Chase', 'Martha', 'Robinson', 73),
#     ('Ace', 'Martha', 'Williams', 38),
#     ('Rocky', 'Simon', 'Nevel', 32)
# ]

# ownersToDogs = {}
# for dog, first, last, age in pets:
#     key = (first, last, age)
#     ownersToDogs.setdefault(key, []).append(dog)

# for (first, last, age), dogs in ownersToDogs.items():
#     print(f"{first} {last}, {age}: {', '.join(dogs)}")

# Задание 14
# textInput = input("Введите строку: ").lower()
# words = textInput.split()

# wordCounts = {}

# for word in words:
#     if word in wordCounts:
#         wordCounts[word] += 1
#     else:
#         wordCounts[word] = 1

# minCount = min(wordCounts.values())

# rareWords = []
# for word in wordCounts:
#     if wordCounts[word] == minCount:
#         rareWords.append(word)

# print(f"Реже встречается слово: {min(rareWords)}")

# Задание 15
# uInput = input("Введите числа через пробел: ").split()

# numbers = []
# for value in uInput:
#     try:
#         numbers.append(int(value))
#     except:
#         print("Ошибка: вводите только числа")
#         exit()

# print(numbers[0], numbers[2])
# print(numbers[:3])

# print(numbers[-5], numbers[-3])
# print(numbers[:-2])

# Задание 16

# letters = []

# letters.append('a')
# letters.append('b')
# letters.extend(['c', 'e'])
# letters.insert(3, 'd')

# print(letters)

# Задание 17
# uInput = input("Введите целые числа через пробел: ").split()

# numbers = []
# for value in uInput:
#     try:
#         numbers.append(int(value))
#     except:
#         print("Ошибка: вводите только целые числа")
#         exit()

# print(f'Сумма элементов: {sum(numbers)}')
# print('Разность максимального и минимального значения:', max(numbers) - min(numbers))

# Задание 18
# d = {1: 1, '2': 2, '3': 3, 4: 4}

# for key in list(d.keys()):
#     if isinstance(key, str):
#         del d[key]

# print(d)

# Задание 19
# while True:
#     userInput = input("Введите числа через пробел: ").split()
    
#     try:
#         arr = list(map(float, userInput))
#         break  
#     except ValueError:
#         print("Ошибка: вводите только числа, разделённые пробелом.")

# maxIndex = arr.index(max(arr))
# minIndex = arr.index(min(arr))

# print("Индекс максимального элемента:", maxIndex)
# print("Индекс минимального элемента:", minIndex)

# Задание 20
# uInput = input("Введите 15 целых чисел через пробел: ").split()

# numbers = []
# for value in uInput:
#     try:
#         numbers.append(int(value))
#     except:
#         print("Ошибка: вводите только целые числа")
#         exit()

# if len(numbers) != 15:
#     print("Ошибка: нужно ввести 15 чисел")
#     exit()

# average = sum(numbers) / len(numbers)
# result = [x - average for x in numbers]
# print("Новый массив:", result)

# Задание 21

# arr1Input = input("Введите 10 чисел для первого массива: ").split()
# arr1 = []
# for val in arr1Input:
#     try:
#         arr1.append(int(val))
#     except:
#         print("Ошибка: вводите только целые числа")
#         exit()

# if len(arr1) != 10:
#     print("Ошибка: нужно ввести ровно 10 чисел")
#     exit()

# arr2Input = input("10 чисел для второго массива: ").split()
# arr2 = []
# for val in arr2Input:
#     try:
#         arr2.append(int(val))
#     except:
#         print("Ошибка: вводите только целые числа")
#         exit()

# if len(arr2) != 10:
#     print("Ошибка: нужно ввести ровно 10 чисел")
#     exit()

# newArr = []
# for i in range(10):
#     if i % 2 == 0:  
#         newArr.append(arr1[i+1])
#     else:       
#         newArr.append(arr2[i-1])
# print("Новый массив:", newArr)

# Задание 22

# import math

# Y = []
# for i in range(12):
#     y = i**2 - 2*i + 19.3 * math.cos(i)
#     Y.append(y)

# print("Исходный массив Y:", Y)

# average = sum(Y) / len(Y)

# newY = [y for y in Y if y < average] + [y for y in Y if y >= average]

# print("Новый массив:", newY) 

# Задание 23
# matrix = []
# for i in range(5):
#     rowInput = input(f"Введите 6 чисел для строки {i+1} через пробел: ").split()
#     if len(rowInput) != 6:
#         print("Ошибка: нужно ввести 6 чисел, а вы ввели ", len(rowInput))
#         exit()
#     row = []
#     for val in rowInput:
#         try:
#             row.append(float(val))
#         except:
#             print("Ошибка: вводите только числа")
#             exit()
#     matrix.append(row)

# colAverages = []
# for j in range(6):
#     colSum = sum(matrix[i][j] for i in range(5))
#     colAverages.append(colSum / 5)

# print("Среднее арифметическое каждого столбца:", colAverages)

# for i, row in enumerate(matrix):
#     print(f"Строка {i+1}: максимум = {max(row)}, минимум = {min(row)}")
    
    # Задание 24
# n = 4
# matrix = [[0]*n for _ in range(n)]

# top = 0
# bottom = n-1
# left = 0
# right = n-1
# num = 1

# while num <= n*n:
#     for j in range(left, right+1):
#         matrix[top][j] = num
#         num += 1
#     top += 1

#     for i in range(top, bottom+1):
#         matrix[i][right] = num
#         num += 1
#     right -= 1

#     for j in range(right, left-1, -1):
#         matrix[bottom][j] = num
#         num += 1
#     bottom -= 1

#     for i in range(bottom, top-1, -1):
#         matrix[i][left] = num
#         num += 1
#     left += 1


# for row in matrix:
#     print(" ".join(f"{x:02d}" for x in row))

# Задание 25

# try:
#     n = int(input("Введите размер квадратной матрицы: "))
# except:
#     print("Ошибка: вводите числа")
#     exit()
    
# matrix = []
# for i in range(n):
#     rowInput = input(f"Введите {n} чисел для строки {i+1} через пробел: ").split()
#     if len(rowInput) != n:
#         print("Ошибка: нужно ввести ровно", n, "чисел")
#         exit()
#     row = []
#     for val in rowInput:
#         try:
#             row.append(float(val))
#         except:
#             print("Ошибка: вводите только числа")
#             exit()
#     matrix.append(row)

# print("\nИсходная матрица:")
# for row in matrix:
#     print(row)

# oneD = []
# for i in range(n):
#     for j in range(i):
#         oneD.append(matrix[i][j])

# print("\nМассив из чисел под гл. диагональю:", oneD)

# sortedOneD = oneD[:]

# for i in range(len(sortedOneD)):
#     for j in range(len(sortedOneD) - 1 - i):
#         if sortedOneD[j] > sortedOneD[j + 1]:
#             sortedOneD[j], sortedOneD[j + 1] = sortedOneD[j + 1], sortedOneD[j]

# print("Массив после сортировки:", sortedOneD)