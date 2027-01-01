#Гонка Зума и Флэша 
n = int(input())
k = int(input())

if k > n:
    print('YES')
elif k < n:
    print('NO')
else:
    print("Don't know")


#Тип треугольника 🔺
a = int(input())
b = int(input())
c = int(input())

if a == b == c:
    print('Равносторонний')
elif a == b or a == c or b == c:
    print('Равнобедренный')
else:
    print('Разносторонний')


#Серединное значение
a = int(input())
b = int(input())
c = int(input())

if (a < b < c) or (c < b < a):
    print(b)
elif (b < a < c) or (c < a < b):
    print(a)
else:
    print(c)


#Количество дней
m = int(input())

if m == 2:
    print(28)
elif m in (4, 6, 9, 11):
    print(30)
else:
    print(31)


#Весовая категория 🥊
w = int(input())

if w < 60:
    print('Легкий вес')
elif w < 64:
    print('Первый полусредний вес')
else:
    print('Полусредний вес')


#Простой калькулятор 🧮
a = int(input())
b = int(input())
op = input()

if op == '+':
    print(a + b)
elif op == '-':
    print(a - b)
elif op == '*':
    print(a * b)
elif op == '/':
    if b == 0:
        print('На ноль делить нельзя!')
    else:
        print(a / b)
else:
    print('Неверная операция')


#Смешение цветов 🎨
c1 = input()
c2 = input()

if c1 == c2 and c1 in ('красный', 'синий', 'желтый'):
    print(c1)
elif (c1 == 'красный' and c2 == 'синий') or (c1 == 'синий' and c2 == 'красный'):
    print('фиолетовый')
elif (c1 == 'красный' and c2 == 'желтый') or (c1 == 'желтый' and c2 == 'красный'):
    print('оранжевый')
elif (c1 == 'синий' and c2 == 'желтый') or (c1 == 'желтый' and c2 == 'синий'):
    print('зеленый')
else:
    print('ошибка цвета')


#Цвет кармана рулетки 🎡
n = int(input())

if n < 0 or n > 36:
    print('ошибка ввода')
elif n == 0:
    print('зеленый')
elif n <= 10:
    print('красный' if n % 2 == 1 else 'черный')
elif n <= 18:
    print('черный' if n % 2 == 1 else 'красный')
elif n <= 28:
    print('красный' if n % 2 == 1 else 'черный')
else:
    print('черный' if n % 2 == 1 else 'красный')










