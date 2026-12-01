
print("Здравствуйте, вас приветствует FitLife MVP!\n")

user_name = input("Введите ваше имя: ")
user_age = int(input("Введите ваш полный возраст: "))
user_weight = float(input("Введите ваш вес в килограммах: "))
user_height = float(input("Введите ваш рост в метрах: "))

# Расчёт индекса массы тела.
bmi = round(user_weight / (user_height ** 2), 1)

# Расчёт рекомендуемой нормы воды в литрах.
water_l = round((user_weight * 30) / 1000, 2)

print("-" * 40)

print(
    f"Отчет для пользователя {user_name}: ({user_age} г.)\n"
    f"Твой индекс массы тела: {bmi}\n"
    f"Рекомендуемая норма воды: {water_l} л. в день\n\n"
    "Расчет окончен. Будьте здоровы!",
)
