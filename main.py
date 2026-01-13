print("=" * 50)
print("АНАЛИЗАТОР СПИСКА ЧИСЕЛ")
print("=" * 50)
input_str = input("Введите числа через пробел: ")
numbers = []
for num_str in input_str.split():
    try:
        if '.' in num_str or ',' in num_str:
            num = float(num_str.replace(',', '.'))
        else:
            num = int(num_str)
        numbers.append(num)
    except ValueError:
        print(f"Пропущено некорректное значение: '{num_str}'")
print(f"\n Введенный список: {numbers}")
print(f"Всего чисел: {len(numbers)}")
total_sum = sum(numbers)
average = total_sum / len(numbers)
max_num = max(numbers)
min_num = min(numbers)
even_count = 0
for num in numbers:
    try:
        if int(num) == num:
            if num % 2 == 0:
                even_count += 1
    except (ValueError, TypeError):
        continue
positive_count = 0
for num in numbers:
    if num>0:
        positive_count+=1
sorted_numbers = sorted(numbers)
print("\n" + "═" * 50)
print("РЕЗУЛЬТАТЫ АНАЛИЗА:")
print("═" * 50)
print(f"Сумма всех чисел: {total_sum}")
print(f"Среднее значение: {average:.2f}")
print(f"Максимальное число: {max_num}")
print(f"Минимальное число: {min_num}")
print(f"Количество четных чисел: {even_count}")
print(f"Количество положительных чисел: {positive_count}")
print(f"Сортированый список: {sorted_numbers}")