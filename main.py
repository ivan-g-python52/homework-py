content = """Война и мир;Лев Толстой;1869;Роман;выдана
1984;Джордж Оруэлл;1949;Антиутопия;доступна
Мастер и Маргарита;Михаил Булгаков;1967;Роман;доступна
"""

with open("book.txt", 'w', encoding='utf-8') as file:
    file.write(content)

def load_books():
    """Загружает список книг из файла"""
    books = []
    try:
        with open("book.txt", 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line:
                    parts = line.split(';')
                    if len(parts) == 5:
                        book = {
                            'title': parts[0],
                            'author': parts[1],
                            'year': int(parts[2]),
                            'genre': parts[3],
                            'status': parts[4]
                        }
                        books.append(book)
    except FileNotFoundError:
        pass
    return books

def save_books(books):
    """Сохраняет список книг в файл"""
    with open('book.txt', 'w', encoding='utf-8') as f:
        for book in books:
            line = f"{book['title']};{book['author']};{book['year']};{book['genre']};{book['status']}"
            f.write(line + '\n')

def add_book():
    """Добавить новую книгу"""
    print("\n=== ДОБАВЛЕНИЕ НОВОЙ КНИГИ ===")
    
    title = input("Название книги: ").strip()
    author = input("Автор: ").strip()
    year = int(input("Год издания: "))
    genre = input("Жанр: ").strip()
    if not 1000<year<2026:
        print("Ошибка: Укажите корректный год издания!")
        return   
    books = load_books()
    for book in books:
        if book['title'].lower() == title.lower() and book['author'].lower() == author.lower():
            print("Такая книга уже есть в библиотеке!")
            return
    
    new_book = {
        'title': title,
        'author': author,
        'year': year,
        'genre': genre,
        'status': 'доступна'
    }
    
    books.append(new_book)
    save_books(books)
    print(f"\n✅ Книга '{title}' успешно добавлена!")


def show_all_books():
    """Показать все книги в библиотеке"""
    books = load_books()
    
    if not books:
        print("=== В БИБЛИОТЕКЕ НЕТ КНИГ ===\n")
        return
    
    print("=== ВСЕ КНИГИ В БИБЛИОТЕКЕ ===\n")
    
    available_count = 0
    borrowed_count = 0
    
    for i, book in enumerate(books, 1):
        if book['status'] == 'доступна':
            status_emoji = '✅'
            available_count += 1
        else:
            status_emoji = '🔄'
            borrowed_count += 1
        
        print(f"{i}. {book['title']} | {book['author']} ({book['year']}) [{book['genre']}] - {status_emoji} {book['status']}")
    
    print(f"\nВсего книг: {len(books)} (доступно: {available_count}, выдано: {borrowed_count})")

def find_book():
    books = load_books()
    print(f"Искать по:\n"
          f"1. Названию\n"
          f"2. Автору\n"
          f"3. Жанру\n"
          f"4. Вернуться")
    try:
        choice = int(input("Выберите критерий поиска: "))
        
        if choice == 1:
            keyword = input("Введите название книги: ").strip().lower()
            results = [b for b in books if keyword in b['title'].lower()]
        elif choice == 2:
            keyword = input("Введите автора: ").strip().lower()
            results = [b for b in books if keyword in b['author'].lower()]
        elif choice == 3:
            keyword = input("Введите жанр: ").strip().lower()
            results = [b for b in books if keyword in b['genre'].lower()]
        elif choice == 4:
            return
        else:
            print("❌ Неверный выбор!")
            return
        
        if results:
            print(f"\n=== НАЙДЕНО КНИГ: {len(results)} ===")
            for i, book in enumerate(results, 1):
                if book['status'] == 'доступна':
                    status_emoji = '✅'
                else:
                    status_emoji = '🔄'
                print(f"{i}. {book['title']} | {book['author']} ({book['year']}) [{book['genre']}] - {status_emoji} {book['status']}")
        else:
            print("\nКниги по заданному критерию не найдены!")
            
    except ValueError:
        print("❌ Пожалуйста, введите число!")


def change_book_status():
    """Изменить статус книги (выдать/вернуть)"""
    books = load_books()
    
    if not books:
        print("\nВ библиотеке нет книг!")
        return
    available_books = []
    borrowed_books = []
    
    for i, book in enumerate(books, 1):
        if book['status'] == 'доступна':
            available_books.append((i, book))
        else:
            borrowed_books.append((i, book))
    
    if available_books:
        print("\nДоступные книги:")
        for num, book in available_books:
            print(f"{num}. {book['title']} | {book['author']} ({book['year']}) [{book['genre']}]")
    else:
        print("\nНет доступных книг")

    if borrowed_books:
        print("\n Выданные книги:")
        for num, book in borrowed_books:
            print(f"{num}. {book['title']} | {book['author']} ({book['year']}) [{book['genre']}] - выдана")
    else:
        print("\n Нет выданных книг")
    
    try:
        choice = int(input("\nВыберите номер книги: "))
        
        selected_book = None
        is_available = False
        for num, book in available_books:
            if num == choice:
                selected_book = book
                is_available = True
                break
        if selected_book is None:
            for num, book in borrowed_books:
                if num == choice:
                    selected_book = book
                    is_available = False
                    break
        
        if selected_book is None:
            print("\n❌ Книга с таким номером не найдена!")
            return
        print("\nДействие:")
        print("1. Выдать книгу")
        print("2. Вернуть книгу")
        action = int(input("Выбор: "))
        if is_available and action == 1:
            reader = input("\nВведите имя читателя: ")
            index = next(i for i, book in enumerate(books) if book['title'] == selected_book['title'])
            books[index]['status'] = 'выдана'
            save_books(books)
            print(f'\n✅ Книга "{selected_book["title"]}" выдана {reader}')

        elif not is_available and action == 2:
            index = next(i for i, book in enumerate(books) if book['title'] == selected_book['title'])
            books[index]['status'] = 'доступна'
            save_books(books)
            reader = input("\nВведите имя читателя: ")
            print(f'\n✅ Книга "{selected_book["title"]}" возвращена в библиотеку (была выдана {reader})')
        else:
            if is_available:
                print("\n❌ Нельзя вернуть книгу, которая уже находится в библиотеке!")
            else:
                print("\n❌ Нельзя выдать книгу, которая уже выдана!")

    except ValueError:
        print("❌ Пожалуйста, введите число!")
    

def show_statistics():
    """Показать статистику библиотеки"""
    books = load_books() 
    if not books:
        print("\nВ библиотеке нет книг!")
        return  
    total = len(books)
    available = sum(1 for b in books if b['status'] == 'доступна')
    borrowed = total - available
    genres = {}
    for book in books:
        genre = book['genre']
        genres[genre] = genres.get(genre, 0) + 1
    
    print("=== СТАТИСТИКА БИБЛИОТЕКИ ===")

    print(f"\n📊 Общая статистика:")
    print(f"   Всего книг: {total}")
    print(f"   Доступно: {available}")
    print(f"   Выдано: {borrowed}")
    genre_counter = 0
    print(f"\n🏆 Топ-3 жанра:")
    if genres:
        for genre, count in sorted(genres.items(), key=lambda x: x[1], reverse=True):
            if genre_counter < 3:
                print(f"   {genre}: {count} книг")
                genre_counter+=1
            else:
                break
    else:
        print("   Нет данных по жанрам")
    
    if books:
        books_with_year = []
        for book in books:
            try:
                year = int(book['year'])
                books_with_year.append((book, year))
            except:
                continue
        if books_with_year:
            oldest = min(books_with_year, key=lambda x: x[1])
            newest = max(books_with_year, key=lambda x: x[1])
            
            print(f"\n📅 Самые старые и новые книги:")
            print(f"   Самая старая: {oldest[0]['title']} ({oldest[1]})")
            print(f"   Самая новая: {newest[0]['title']} ({newest[1]})")



def show_main_menu():
    print("\n" + "="*40)
    print("📚 МИНИ-БИБЛИОТЕКА")
    print("="*40)
    print("1. 📖 Показать все книги")
    print("2. ➕ Добавить книгу")
    print("3. 🔍 Найти книгу")
    print("4. 🔄 Выдать/вернуть книгу")
    print("5. 📊 Статистика")
    print("6. ❌ Выход")
    print("="*40)
    choice = int(input("Выберите действие (1-6): "))
    return choice


def main():
    print("ДОБРО ПОЖАЛОВАТЬ В БИБЛИОТЕКУ!")
    
    while True:
        choice = show_main_menu()
        if choice == 1:
            show_all_books()
        elif choice == 2:
            add_book()
        elif choice == 3:
            find_book()
        elif choice == 4:
            change_book_status()
        elif choice == 5:
            show_statistics()
        elif choice == 6:
            break
        else:
            print("Ошибка")



if __name__ == "__main__":
    main()