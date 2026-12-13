def razi(count):
    if count % 100 in (11, 12, 13, 14):
        return "раз"
    if count % 10 == 1:
        return "раз"
    if count % 10 in (2, 3, 4):
        return "раза"
    return "раз"

def podshet():
    text = input("Введите текст: ").lower()
    letter_counts = {}

    for i in text:
        if 'а' <= i <= 'я' or i == 'ё':
            if i in letter_counts:
                letter_counts[i] += 1
            else:
                letter_counts[i] = 1

    print("\nРезультат:")
    for i in sorted(letter_counts.keys()):
        count = letter_counts[i]
        print(f"{i} — {count} {razi(count)}")

podshet()