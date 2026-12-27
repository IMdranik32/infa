question = ""
right_answer = ""
current_answer =[]

question = input("Введите вопрос-подсказку для отгадываемого слова: ")

right_answer = input("Введите отгадываемое слово: ")

for _ in range(len(right_answer)):
    current_answer.append("*")

for _ in range (30):
    print()

is_guessed = False

while is_guessed == False:
    print("Отгадайте слово по буквам")

    print("Подсказка: ")
    print(question)

    print()

    print("Отгаданное слово: ")

    for item in current_answer:
        print(item, end=" ")

    print()
    print()

    current_letter = input("Введите букву, которая может быть в загаданном слове: ")

    is_find = False

    for i in range(0, len(right_answer)):
        if current_letter == right_answer[i]:
            current_answer[i] = current_letter
            is_find = True

    if is_find == True:
        print("Ура! Данная буква есть в слове!")
    else:
        print("К сожалению, данной буквы НЕТ в слове!")

    is_guessed = True
    for item in current_answer:
        if item == "*":
            is_guessed = False
            break

    print()
    print("===============")
    print()


print("Поздравляем, вы отгадали слово!")

print(f"Вопрос: {question}")
print(f"Ответ: {right_answer}")