while True:
    packets = input("Введите строку из 0 и 1 (минимум 5 символов): ")
    if len(packets) >= 5 and all(packet in "01" for packet in packets):
        break
    print("Допустимы только 0 и 1. Длина строки должна быть не меньше 5.")

total = len(packets)
lost = packets.count("0")
current_streak = 0
longest_streak = 0

for packet in packets:
    if packet == "0":
        current_streak += 1
        longest_streak = max(longest_streak, current_streak)
    else:
        current_streak = 0

loss_percent = lost / total * 100

if loss_percent <= 1:
    quality = "отличное"
elif loss_percent <= 5:
    quality = "хорошее"
elif loss_percent <= 10:
    quality = "удовлетворительное"
elif loss_percent <= 20:
    quality = "плохое"
else:
    quality = "критическое состояние сети"

print(f"Общее количество пакетов: {total}")
print(f"Количество потерянных пакетов: {lost}")
print(f"Длина самой длинной последовательности потерянных пакетов: {longest_streak}")
print(f"Процент потерь: {loss_percent:.1f}%")
print(f"Качество связи: {quality}")
