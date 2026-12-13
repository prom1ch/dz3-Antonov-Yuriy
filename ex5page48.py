def sum(a, b, c):
    maximum = max(a, b, c)
    minimum = min(a, b, c)
    return maximum + minimum

print("Введите три числа:")
one = float(input("Число 1: "))
two = float(input("Число 2: "))
three = float(input("Число 3: "))

answer = sum(one, two, three)
print("Сумма большего и меньшего чисел:", answer)