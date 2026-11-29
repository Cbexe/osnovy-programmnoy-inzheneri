import random
import time

while True:
    try:
        n = int(input("Введите количество примеров: "))
        if n > 0:
            break
    except ValueError:
        pass
    print("Введите положительное целое число.")

correct = 0
total_time = 0

for number in range(1, n + 1):
    a = random.randint(2, 9)
    b = random.randint(2, 9)
    print(f"Вопрос {number}/{n}")

    start = time.perf_counter()
    while True:
        try:
            answer = int(input(f"{a} × {b} = "))
            break
        except ValueError:
            print("Пожалуйста, введите целое число!")

    elapsed = time.perf_counter() - start
    total_time += elapsed
    if answer == a * b:
        correct += 1
        print(f"Верно! (Время: {elapsed:.1f} сек)")
    else:
        print(f"Неверно! Правильно: {a * b} (Время: {elapsed:.1f} сек)")

print("\nСТАТИСТИКА")
print(f"Общее время: {total_time:.1f} сек")
print(f"Среднее время на вопрос: {total_time / n:.1f} сек")
print(f"Правильных ответов: {correct}/{n}")
print(f"Процент правильных: {correct / n * 100:.1f}%")
