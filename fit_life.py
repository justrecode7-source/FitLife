
print("Здравствуйте, вас приветствует FitLife MVP!\n")

# Объявление констант.
WATER_RATE = 30
ML_IN_LITER = 1000

# Получение данных от пользователя и обработка ошибки ValueError через try-except.
try:
    user_name = input("Введите ваше имя: ")
    user_age = int(input("Введите ваш полный возраст: "))
    user_weight = float(input("Введите ваш вес в килограммах: "))
    user_height = float(input("Введите ваш рост в метрах: "))
except ValueError:
    print("Ошибка ввода! Пожалуйста, введите корректные данные.")
    exit()

# Проверка на корректность введенных данных.
if user_weight <= 0 or user_height <= 0:
    print("Ошибка ввода! Вес и рост должны быть больше нуля.")
    exit()

# Расчёт индекса массы тела.
bmi = user_weight / (user_height ** 2)

# Расчёт рекомендуемой нормы воды в литрах.
water_litres = (user_weight * WATER_RATE) / ML_IN_LITER

print("-" * 40)

print(
    f"Отчет для пользователя {user_name}: ({user_age} г.)\n"
    f"Твой индекс массы тела: {bmi:.1f}\n"
    f"Рекомендуемая норма воды: {water_litres:.1f} л. в день\n\n"
    "Расчет окончен. Будьте здоровы!",
)
