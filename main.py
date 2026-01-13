import random
import time

def generate_hint(secret, guess):
    diff = abs(secret - guess)
    if diff == 0:
        return "Угадал!"
    if diff <= 5:
        closeness = "Горячо!"
    elif diff <= 15:
        closeness = "Тепло"
    else:
        closeness = "Холодно"
    
    if secret > guess:
        direction = "больше"
    else:
        direction = "меньше"
    return f"{closeness} {direction}"

def calculate_score(attempts, game_time):
    score = 100 - (attempts * 10)
    if game_time < 10:
        score += 50
    elif game_time < 30:
        score += 30
    elif game_time < 60:
        score += 10
    if score < 0:
        return 0
    return score

def play_game():
    print("=" * 40)
    print("Игра 'Угадай число'")
    print("=" * 40)
    secret_number = random.randint(1, 100)
    attempts = 0
    start_time = time.time()
    print("Я загадал число от 1 до 100.")
    print("Попробуй угадать!")
    while True:
        try:
            guess = int(input(f"Попытка {attempts + 1}. Твое предположение: "))
            if guess < 1 or guess > 100:
                print("Число должно быть от 1 до 100!")
                continue   
            attempts += 1
            hint = generate_hint(secret_number, guess)
            print(f"Подсказка: {hint}")
            if guess == secret_number:
                end_time = time.time()
                game_time = end_time - start_time
                print(f"Поздравляю! Ты угадал число {secret_number}!")
                print(f"Количество попыток: {attempts}")
                print(f"Время: {game_time:.1f} секунд")
                score = calculate_score(attempts, game_time)
                print(f"Твой счет: {score} очков")
                return True, attempts, game_time, score       
        except ValueError:
            print("Пожалуйста, введите целое число!")

def show_statistics(games_history):
    if not games_history:
        print("Статистика пуста. Сыграйте хотя бы одну игру!")
        return
    print("=" * 40)
    print("Статистика игр")
    print("=" * 40)
    total_games = len(games_history)
    won_games = 0
    for game in games_history:
        if game[0]:
            won_games += 1
    total_attempts = 0
    for game in games_history:
        if game[0]:
            total_attempts += game[1]
    total_time = 0
    for game in games_history:
        if game[0]:
            total_time += game[2]
    has_won_games = False
    for game in games_history:
        if game[0]:
            has_won_games = True
            break
    if has_won_games:
        best_score = 0
        for game in games_history:
            if game[0] and game[3] > best_score:
                best_score = game[3]
    else:
        best_score = 0
    print(f"Всего сыграно игр: {total_games}")
    print(f"Выиграно игр: {won_games}")
    if won_games > 0:
        print(f"Процент побед: {(won_games / total_games * 100):.1f}%")
        print(f"Среднее количество попыток: {total_attempts / won_games:.1f}")
        print(f"Среднее время игры: {total_time / won_games:.1f} секунд")
        print(f"Лучший счет: {best_score}")
    print("История игр:")
    print("-" * 60)
    print("№  | Результат | Попыток | Время (сек) | Очки")
    print("-" * 60)
    for i, game in enumerate(games_history, 1):
        result = "Выигрыш" if game[0] else "Проигрыш"
        attempts = game[1]
        game_time = game[2]
        score = game[3] if game[0] else 0
        
        print(f"{i:2} | {result:^9} | {attempts:^7} | {game_time:^11.1f} | {score:^5}")

games_history = []   
while True:
    print("=" * 40)
    print("Главное меню")
    print("=" * 40)
    print("1. Новая игра")
    print("2. Показать статистику")
    print("3. Выход")
    choice = input("Выберите действие (1-3): ")   
    if choice == '1':
        print("-" * 40)
        result = play_game()
        games_history.append(result)
        while True:
            again = input("Хочешь сыграть еще раз? (да/нет): ").lower()
            if again in ['да', 'д', 'yes', 'y']:
                break
            elif again in ['нет', 'н', 'no', 'n']:
                break
            else:
                print("Пожалуйста, введите 'да' или 'нет'")
        if again in ['нет', 'н', 'no', 'n']:
            continue    
    elif choice == '2':
        show_statistics(games_history) 
    elif choice == '3':
        print("Спасибо за игру! До свидания!")
        break 
    else:
        print("Неверный выбор. Пожалуйста, введите 1, 2 или 3.")