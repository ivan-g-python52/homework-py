def calculate_grades(name,grades):
    print("=" * 50)
    print("КАЛЬКУЛЯТОР ОЦЕНОК СТУДЕНТА")
    print("=" * 50)
    average = sum(grades) / len(grades)
    if average >= 90:
        letter_grade = "A"
    elif average >= 80:
        letter_grade = "B"
    elif average >= 70:
        letter_grade = "C"
    elif average >= 60:
        letter_grade = "D"
    else:
        letter_grade = "F"
    passed = average >= 79
    highest = max(grades)
    lowest = min(grades)
    print("\n" + "=" * 50)
    print(f"РЕЗУЛЬТАТЫ СТУДЕНТА {name}:")
    print("=" * 50)
    print(f"Оценки за все экзамены: {grades}")
    print(f"Средний балл: {average:.2f}")
    print(f"Итоговая оценка: {letter_grade}")
    if passed:
        print("Студент сдал экзамен")
    else:
        print("Студент не сдал экзамен")
    print(f"Самая высокая оценка: {highest}")
    print(f"Самая низкая оценка: {lowest}") 
    return {
        'grades': grades,
        'average': average,
        'letter_grade': letter_grade,
        'passed': passed,
        'highest': highest,
        'lowest': lowest
    }

while True:
    student_name = input("Введите имя студента")
    grades = []
    i=1
    while i<=5:
        try:
            grade = int(input(f"Введите оценку за экзамен {i} (0-100): "))
            if 0 <= grade <= 100:
                grades.append(grade)
                i+=1
            else:
                print("Ошибка: оценка должна быть от 0 до 100!")
        except ValueError:
            print("Ошибка: введите целое число!")
    results = calculate_grades(student_name, grades)
    print("\n" + "=" * 50)
    choice = input("Хотите рассчитать оценки для другого студента? (да/нет): ").lower()
    if choice not in ['да', 'д', 'yes', 'y']:
        print("Программа завершена.")
        break