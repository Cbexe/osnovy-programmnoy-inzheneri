def is_valid_card(card_number):
    digits = card_number.replace(" ", "").replace("-", "")
    if not 13 <= len(digits) <= 19 or any(digit not in "0123456789" for digit in digits):
        return False
    if digits[0] == "0":
        return False

    checksum = 0
    for index, digit in enumerate(reversed(digits)):
        value = int(digit)
        if index % 2 == 1:
            value *= 2
            if value > 9:
                value -= 9
        checksum += value

    return checksum % 10 == 0


card_number = input("Введите номер карты: ")
if is_valid_card(card_number):
    print("Номер карты прошёл проверку по алгоритму Луна.")
else:
    print("Номер карты не прошёл проверку.")
