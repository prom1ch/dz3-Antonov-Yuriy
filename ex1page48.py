def ploshad(x1, y1, x2, y2, x3, y3):
    s = abs((x1 - x3) * (y2 - y3) - (x2 - x3) * (y1 - y3)) / 2
    return s

print("Введите координаты вершин треугольника:")
x1 = float(input("x1 = "))
y1 = float(input("y1 = "))
x2 = float(input("x2 = "))
y2 = float(input("y2 = "))
x3 = float(input("x3 = "))
y3 = float(input("y3 = "))

S = ploshad(x1, y1, x2, y2, x3, y3)
print(f"Площадь треугольника: {S}")