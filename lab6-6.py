try:
    a = input("Введите список чисел через пробел: ").split()
    b = list(map(float,a))
    if b == sorted(b):
        print("Ваш список отсортирован")
    elif b == sorted(b, reverse=True):
        print("Ваш список отсортирован в обратном порядке")
    else:
        print("Ваш список не отсортирован")
except:
    print("Вы неккоректно ввели числа!")