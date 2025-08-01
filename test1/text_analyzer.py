
text = input("Введіть декілька речень тексту: ")

total_characters = len(text)

words = text.split()

total_words = len(words)

import re
sentences = re.split(r'[.!?]+', text)
sentences = [s.strip() for s in sentences if s.strip()]
total_sentences = len(sentences)

clean_words = []
for word in words:
    clean_word = re.sub(r'[^\w]', '', word.lower())
    if clean_word:
        clean_words.append(clean_word)

unique_words = list(set(clean_words))
unique_words.sort()

total_unique_words = len(unique_words)

print("\n" + "="*50)
print("РЕЗУЛЬТАТИ АНАЛІЗУ ТЕКСТУ")
print("="*50)
print(f"1. Загальна кількість символів: {total_characters}")
print(f"2. Кількість слів: {total_words}")
print(f"3. Кількість речень: {total_sentences}")
print(f"4. Кількість унікальних слів: {total_unique_words}")
print(f"5. Список унікальних слів:")
for i, word in enumerate(unique_words, 1):
    print(f"   {i}. {word}")
print("="*50)
