def razi(count):
    if count % 100 in (11, 12, 13, 14):
        return "раз"
    if count % 10 == 1:
        return "раз"
    if count % 10 in (2, 3, 4):
        return "раза"
    return "раз"

def podshet():
    alphavit = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
    counts = [0] * len(alphavit) 
    
    text = input("\nВведите текст: ").lower()

    for i in text:
        if i in alphavit:
            index = alphavit.index(i)
            counts[index] += 1

    print("\nРезультат:")
    for i in range(len(alphavit)):
        count = counts[i]
        if count > 0:
            i = alphavit[i]
            print(f"{i} — {count} {razi(count)}")

podshet()