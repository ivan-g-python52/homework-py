print("=" * 50)
print("КОНВЕРТЕР ТЕМПЕРАТУРЫ")
print("=" * 50)

print("Выберите направление конвертации:")
print("1. Цельсий → Фаренгейт")
print("2. Фаренгейт → Цельсий")
choice = input("Введите номер выбора (1 или 2)")
temperature = float(input("Введите температуру: ").replace(',', '.'))
if choice == '1':
    if temperature < -273.15:
        print("Ошибка: температура ниже абсолютного нуля (-273.15 °C)!")
    else:
        fahrenheit = (temperature * 9/5) + 32
        print(f"{temperature} °C = {fahrenheit:.2f} °F")
elif choice == '2':
    if temperature < -459.67:
        print("Ошибка: температура ниже абсолютного нуля (-459.67 °F)!")
    else:
        celsius = (temperature - 32) * 5/9
        print(f"{temperature} °F = {celsius:.2f} °C")
else:
    print("Ошибка: Введите корректное направление конвертации")