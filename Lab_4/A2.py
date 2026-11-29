def draw_rectangle(rows, columns, symbol):
    for row in range(rows):
        for column in range(columns):
            print(symbol, end="")
        print()


def draw_triangle(rows, symbol):
    for row in range(1, rows + 1):
        for column in range(row):
            print(symbol, end="")
        print()


def draw_frame(rows, columns, symbol):
    for row in range(rows):
        for column in range(columns):
            if row in (0, rows - 1) or column in (0, columns - 1):
                print(symbol, end="")
            else:
                print(" ", end="")
        print()


while True:
    try:
        n = int(input("Введите количество строк: "))
        m = int(input("Введите количество столбцов: "))
        if n > 0 and m > 0:
            break
    except ValueError:
        pass
    print("Размеры должны быть положительными целыми числами.")

print(f"\nПРЯМОУГОЛЬНИК {n}x{m}")
draw_rectangle(n, m, "#")
print("\nПРАВЫЙ ТРЕУГОЛЬНИК")
draw_triangle(n, "#")
print(f"\nРАМКА {n}x{m}")
draw_frame(n, m, "#")
