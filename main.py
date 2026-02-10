from datetime import datetime

MOOD_FILE = "mood_diary.txt"

def get_today_date():
    """Возвращает текущую дату"""
    return datetime.now().strftime("%Y-%m-%d")

def file_exists(filename):
    """Проверяет существование файла"""
    try:
        with open(filename, "r", encoding="utf-8"):
            return True
    except FileNotFoundError:
        return False

def add_mood_entry():
    """Добавляет новую запись"""
    print("\n=== ДНЕВНИК НАСТРОЕНИЯ ===")
    date_input = input("\nВведите дату (Enter для сегодня): ").strip()
    date = date_input if date_input else get_today_date()
    while True:
        mood_input = input("Настроение (1-5): ").strip()
        try:
            mood = int(mood_input)
            if 1 <= mood <= 5:
                break
            else:
                print("❌ Должно быть от 1 до 5!")
        except ValueError:
            print("❌ Введите число!")
    description = input("Опишите день: ").strip()
    if not description:
        description = "Без описания"
    emoji = {1: "😢", 2: "😔", 3: "😐", 4: "🙂", 5: "😊"}.get(mood, "")
    entry = f"\n[{date}] Настроение: {mood}/5 {emoji}\n{description}\n"
    
    try:
        with open(MOOD_FILE, "a", encoding="utf-8") as file:
            file.write(entry + "-"*30 + "\n")
        print(f"\n✅ Запись за {date} сохранена!")
        return True
    except Exception as e:
        print(f"❌ Ошибка сохранения: {e}")
        return False

def calculate_days_ago(days):
    """Вычисляет дату, которая была N дней назад"""
    today = datetime.now()
    current_day = today.day
    current_month = today.month
    current_year = today.year
    days_in_month = {
        "1":31,
        "2":28,
        "3":31,
        "4":30,
        "5":31,
        "6":30,
        "7":31,
        "8":31,
        "9":30,
        "10":31,
        "11":30,
        "12":31
    }
    if current_year%4==0 and current_year%100!=0:
        days_in_month["2"]=29
    elif current_year%400==0:
        days_in_month["2"]=29
    new_day = current_day - days
    if new_day <= 0:
        new_day += days_in_month[str(current_month - 1)]
        new_month = current_month - 1
        if new_month <= 0:
            new_month = 12
            new_year = current_year - 1
        else:
            new_year = current_year
    else:
        new_month = current_month
        new_year = current_year
    
    return f"{new_year:04d}-{new_month:02d}-{new_day:02d}"

def show_stats():
    """Показывает статистику"""
    if not file_exists(MOOD_FILE):
        print("📊 Нет записей для анализа!")
        return
    
    try:
        with open(MOOD_FILE, "r", encoding="utf-8") as file:
            lines = file.readlines()
    except Exception as e:
        print(f"❌ Ошибка чтения файла: {e}")
        return
    
    moods = []
    date_mood_pairs = []
    
    for line in lines:
        line = line.strip()
        
        if line.startswith("[") and "Настроение:" in line:
            try:
                date_start = line.find("[") + 1
                date_end = line.find("]")
                date = line[date_start:date_end]
                mood_start = line.find("Настроение:") + 11
                mood_end = line.find("/", mood_start)
                if mood_end == -1:
                    mood_end = line.find(" ", mood_start)
                mood_str = line[mood_start:mood_end].strip()
                mood = int(mood_str)
                
                moods.append(mood)
                date_mood_pairs.append((date, mood))
            except (ValueError, IndexError):
                continue
    
    if not moods:
        print("📊 Нет записей для анализа!")
        return
    week_ago_date = calculate_days_ago(7)
    
    print("\n=== СТАТИСТИКА ===")
    print(f"\n📊 Всего записей: {len(moods)}")
    print(f"📈 Среднее настроение за все время: {sum(moods)/len(moods):.1f}/5")
    recent_moods = []
    recent_date_moods = []
    
    for date_str, mood in date_mood_pairs:
        if date_str >= week_ago_date:
            recent_moods.append(mood)
            recent_date_moods.append((date_str, mood))
    
    if recent_moods:
        avg_recent = sum(recent_moods) / len(recent_moods)
        print(f"\n📅 За последние 7 дней (с {week_ago_date}):")
        print(f"   📝 Записей: {len(recent_moods)}")
        print(f"   📊 Среднее настроение: {avg_recent:.1f}/5")
        if recent_date_moods:
            happiest = max(recent_date_moods, key=lambda x: x[1])
            emoji = {1: "😢", 2: "😔", 3: "😐", 4: "🙂", 5: "😊"}.get(happiest[1], "")
            print(f"   🎉 Самый счастливый день: {happiest[0]} ({happiest[1]}/5) {emoji}")
    else:
        print(f"\n📅 Нет записей за последние 7 дней (с {week_ago_date})")
    if date_mood_pairs:
        all_time_happiest = max(date_mood_pairs, key=lambda x: x[1])
        emoji = {1: "😢", 2: "😔", 3: "😐", 4: "🙂", 5: "😊"}.get(all_time_happiest[1], "")
        print(f"\n🏆 Самый счастливый день за все время:")
        print(f"   📅 {all_time_happiest[0]} - {all_time_happiest[1]}/5 {emoji}")
    print(f"\n📈 Распределение настроений за все время:")
    for i in range(5, 0, -1):
        count = sum(1 for m in moods if m == i)
        if count > 0:
            emoji = {1: "😢", 2: "😔", 3: "😐", 4: "🙂", 5: "😊"}.get(i, "")
            bar = "▇" * count
            print(f"   {i}/5 {emoji}: {bar} ({count} записей)")

def show_all_entries():
    """Показывает все записи"""
    if not file_exists(MOOD_FILE):
        print("📖 Дневник пуст!")
        return
    
    print("\n=== ВСЕ ЗАПИСИ ===")
    
    try:
        with open(MOOD_FILE, "r", encoding="utf-8") as file:
            content = file.read()
        print(content)
    except Exception as e:
        print(f"❌ Ошибка чтения: {e}")

def main():
    """Главная функция"""
    print("✨ ДОБРО ПОЖАЛОВАТЬ В ДНЕВНИК НАСТРОЕНИЯ! ✨")
    if not file_exists(MOOD_FILE):
        try:
            with open(MOOD_FILE, "w", encoding="utf-8") as file:
                file.write("="*40 + "\n")
                file.write("       ДНЕВНИК НАСТРОЕНИЯ\n")
                file.write("="*40 + "\n\n")
        except Exception as e:
            print(f"❌ Ошибка создания файла: {e}")
    
    while True:
        print("\n" + "="*30)
        print("   ГЛАВНОЕ МЕНЮ")
        print("="*30)
        print("1. 📝 Добавить запись")
        print("2. 📊 Показать статистику")
        print("3. 📖 Показать все записи")
        print("4. ❌ Выйти")
        
        choice = input("\nВыберите действие (1-4): ").strip()
        
        if choice == "1":
            success = add_mood_entry()
            
            if success:
                while True:
                    more = input("\nДобавить еще запись? (да/нет): ").lower().strip()
                    if more in ["да", "yes", "y", "д"]:
                        add_mood_entry()
                    elif more in ["нет", "no", "n", "н"]:
                        break
                    else:
                        print("❌ Введите 'да' или 'нет'")
                        
        elif choice == "2":
            show_stats()
        elif choice == "3":
            show_all_entries()
        elif choice == "4":
            print("\n👋 До свидания! Будьте счастливы!")
            break
        else:
            print("❌ Пожалуйста, выберите от 1 до 4")

if __name__ == "__main__":
    main()