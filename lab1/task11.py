age = int(input("Введите возраст: "))
income = int(input("Введите ежемесячный доход: "))
amount = int(input("Введите сумму запрашиваемого кредита: "))
month = int(input("Введите срок кредита(месяцы): "))
history = input("Введите вашу кредитную историю(отличная/хорошая/удовлетворительная/плохая): ").lower().strip()
guarantor = input("Есть ли у Вас поручитель(да/нет)? ").lower().strip()
pledge = input("Есть ли у Вас залог(да/нет)? ").lower().strip()

month_pay = amount / month
PND = (month_pay / income) * 100
points = 0

if PND > 50:
    print("\nРиск: Критический")
    print("Отклонено. Риск невозврата запредельный, выдача запрещена нормативами регулятора.")
else:
    if 23 <= age <= 55:
        points += 15
    elif 18 <= age <= 22 or 56 <= age <= 65:
        points += 10
        
    if history == "отличная":
        points += 40
    elif history == "хорошая":
        points += 30
    elif history == "удовлетворительная":
        points += 15

    if pledge == "да":
        points += 20
    elif guarantor == "да":
        points += 10

    if amount <= income * 12:
        points += 25
    elif income * 12 < amount < income * 36:
        points += 15
    else:
        points += 5

    if 80 <= points <= 100:
        print("Риск: Низкий")
        print("Одобрено. Идеальный заемщик.")
        print("Минимальная ставка рынка 12%")
    elif 55 <= points <= 79:
        print("Риск: Средний")
        print("Одобрено. Стандартный клиент. При ПДН ближе к 40% могут запросить поручителя.")
        print("Ставка 15%")
    else: # Если баллов <= 54
        print("Риск: Высокий")
        print("Одобрено с условиями. Кредит выдадут только при наличии залога или поручителей для снижения риска банка.")
        print("Максимальная ставка 19%")
