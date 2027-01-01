#Принадлежность 1
x = int(input())

if -1 < x < 17:
    print('YES')
else:
    print('NO')


#Принадлежность 2
x = int(input())

if x <= -3 or x >= 7:
    print('YES')
else:
    print('NO')


#Принадлежность 3
x = int(input())

if (-30 < x <= -2) or (7 < x <= 25):
    print('YES')
else:
    print('NO')


#Красивое число 🌸🌶️
x = int(input())

is_four_digit = 1000 <= x <= 9999
is_divisible = (x % 7 == 0) or (x % 17 == 0)

if is_four_digit and is_divisible:
    print('YES')
else:
    print('NO')


#Неравенство треугольника △
a = int(input())
b = int(input())
c = int(input())

if a + b > c and a + c > b and b + c > a:
    print('YES')
else:
    print('NO')


#Високосный год 📅
year = int(input())

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print('YES')
else:
    print('NO')













