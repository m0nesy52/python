price = int(input("Введите сумму покупки: "))
age = int(input("Введите Ваш возраст: "))
is_birthday = input("Сегодня Ваш день рождения(да/нет): ")
is_vip = input("Вы VIP-клиент(да/нет): ")
disc = 0
if price > 1000:
    disc += 10
if age >= 63:
    disc += 5
if is_birthday == "да":
    disc += 5
if is_vip == "да":
    disc +=15
if (disc > 25):
    disc = 25
print(f"Ваша скидка: {disc}%")

