print("=" * 40)
print("ПРОСТОЙ КАЛЬКУЛЯТОР")
print("=" * 40)
    
try:
    num1 = float(input("Введите первое число: "))
    num2 = float(input("Введите второе число: "))
    operation = input("Введите операцию (+, -, *, /): ").strip()     
    print("\n" + "-" * 40)
    if operation == '+':
        result = num1 + num2
        print(f"Результат: {num1} + {num2} = {result}")      
    elif operation == '-':
        result = num1 - num2
        print(f"Результат: {num1} - {num2} = {result}")        
    elif operation == '*':
        result = num1 * num2
        print(f"Результат: {num1} * {num2} = {result}")     
    elif operation == '/':
        if num2 == 0:
            print("Ошибка: деление на ноль!")
        else:
            result = num1 / num2
            print(f"Результат: {num1} / {num2} = {result}")           
    else:
        print("Ошибка: неизвестная операция")            
except ValueError:
    print("Ошибка: введите корректные числа!")
