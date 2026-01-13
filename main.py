print("=" * 50)
print("АНАЛИЗАТОР ТЕКСТА")
print("=" * 50)
text = input("Введите текст для анализа:\n")

total_chars = len(text)
chars_no_spaces = 0
for char in text:
    if char != ' ':
        chars_no_spaces += 1
current_word = ""
words = []
for char in text:
    if char.isalnum() or char in "-'":
        current_word += char
    elif current_word:
        words.append(current_word)
        current_word = ""
if current_word:
    words.append(current_word)   
word_count = len(words)  
sentence_endings = ".!?"
sentence_count = 0
in_sentence = False
for char in text:
    if char.isalnum():
        if not in_sentence:
                in_sentence = True
    elif char in sentence_endings and in_sentence:
        sentence_count += 1
        in_sentence = False
if in_sentence:
    sentence_count += 1
if words:
    longest_word = words[0]
    shortest_word = words[0]
    for word in words:
        if len(word) > len(longest_word):
            longest_word = word
        if len(word) < len(shortest_word):
            shortest_word = word
else:
    longest_word = shortest_word = "Нет слов"
total_letters = 0
uppercase_letters = 0  
for char in text:
    if char.isalpha():
        total_letters += 1
        if char.isupper():
            uppercase_letters += 1   
if total_letters > 0:
    uppercase_percentage = (uppercase_letters / total_letters) * 100
else:
    uppercase_percentage = 0
unique_words_set = set()
for word in words:
    unique_words_set.add(word.lower())
print("\n" + "=" * 50)
print("РЕЗУЛЬТАТЫ АНАЛИЗА:")
print("=" * 50)
print(f"Всего символов: {total_chars}")
print(f"Символов без пробелов: {chars_no_spaces}")
print(f"Всего слов: {word_count}")
if words:
    print(f"Самое длинное слово: '{longest_word}' ({len(longest_word)} симв.)")
    print(f"Самое короткое слово: '{shortest_word}' ({len(shortest_word)} симв.)")
print(f"Всего предложений: {sentence_count}")