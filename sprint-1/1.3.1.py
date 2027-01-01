#Пароль 🔒
password = input()
confirm = input()

if password == confirm:
    print('Пароль принят')
else:
    print('Пароль не принят')


#Чётное / Нечётное
x = int(input())

if x % 2 == 0:
    print('Четное')
else:
    print('Нечетное')


#Роскомнадзор 🔞
age = int(input())

if age >= 18:
    print('Доступ разрешен')
else:
    print('Доступ запрещен')


#Наименьшее из двух чисел
a = int(input())
b = int(input())

if a < b:
    print(a)
else:
    print(b)


#Арифметическая прогрессия
a = int(input())
b = int(input())
c = int(input())

if b - a == c - b:
    print('YES')
else:
    print('NO')


#Соотношение
x = int(input())
d1 = x // 1000             
d2 = (x // 100) % 10       
d3 = (x // 10) % 10        
d4 = x % 10                

if d1 + d4 == d2 - d3:
    print('ДА')
else:
    print('НЕТ')


print('Russia')
print('county')
