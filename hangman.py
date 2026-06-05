import random
word_list = ["PYTHON", "JAVA", "KOTLIN", "SWIFT", "RUBY", "GOLANG", "RUST", "TYPESCRIPT"]
def get_word():
    return random.choice(word_list)
def display_hangman(tries):
    stages = [  # финальное состояние: голова, торс, обе руки, обе ноги
                '''
                   --------
                   |      |
                   |      O
                   |     \\|/
                   |      |
                   |     / \\
                   -
                ''',
                # голова, торс, обе руки, одна нога
                '''
                   --------
                   |      |
                   |      O
                   |     \\|/
                   |      |
                   |     / 
                   -
                ''',
                # голова, торс, обе руки
                '''
                   --------
                   |      |
                   |      O
                   |     \\|/
                   |      |
                   |      
                   -
                ''',
                # голова, торс и одна рука
                '''
                   --------
                   |      |
                   |      O
                   |     \\|
                   |      |
                   |     
                   -
                ''',
                # голова и торс
                '''
                   --------
                   |      |
                   |      O
                   |      |
                   |      |
                   |     
                   -
                ''',
                # голова
                '''
                   --------
                   |      |
                   |      O
                   |    
                   |      
                   |     
                   -
                ''',
                # начальное состояние
                '''
                   --------
                   |      |
                   |      
                   |    
                   |      
                   |     
                   -
                '''
    ]
    return stages[tries]
def play(word):
    word_completion = '_' * len(word)
    guessed = False
    guessed_letters = []
    guessed_words = []
    tries = 6
    print("\nДавайте играть в угадайку слов!")
    if len(word) > 1:
        print(f"Первая буква: {word[0]}, последняя буква: {word[-1]}")
    else:
        print(f"Слово состоит из одной буквы: {word[0]}")
    print(display_hangman(tries))
    print(' '.join(word_completion))
    print()
    while not guessed and tries > 0:
        guess = input("Введите букву или слово целиком: ").upper().strip()
        if len(guess) == 0:
            print("Вы ничего не ввели. Попробуйте снова.")
        if len(guess) == 1 and not guess.isalpha():
            print("Можно вводить только буквы алфавита!")
        if len(guess) > 1:
            if guess == word:
                guessed = True
                word_completion = word
            else:
                if guess not in guessed_words:
                    guessed_words.append(guess)
                    tries -= 1
                    print(f"Неверно! Осталось попыток: {tries}")
                else:
                    print(f"Вы уже называли слово '{guess}'. Попробуйте другое.")
            print(display_hangman(tries))
            print(' '.join(word_completion))
        if guess in guessed_letters:
            print(f"Вы уже называли букву '{guess}'. Попробуйте другую.")
            print(display_hangman(tries))
            print(' '.join(word_completion))
        guessed_letters.append(guess)
        if guess in word:
            print(f"Верно! Буква '{guess}' есть в слове.")
            new_completion = list(word_completion)
            for i, ch in enumerate(word):
                if ch == guess:
                    new_completion[i] = guess
            word_completion = ''.join(new_completion)
            if '_' not in word_completion:
                guessed = True
        else:
            tries -= 1
            print(f"Неверно! Буквы '{guess}' нет в слове. Осталось попыток: {tries}")
        print(display_hangman(tries))
        print(' '.join(word_completion))
    if guessed:
        print("\nПоздравляем, вы угадали слово! Вы победили!")
    else:
        print(f"\nВы проиграли. Загаданное слово было: {word}")
    print("Спасибо за игру!\n")
def end():
    print("Добро пожаловать в игру 'Виселица'!")
    while True:
        secret_word = get_word()
        play(secret_word)
        again = input("Хотите сыграть ещё раз? да, нет: ").lower()
        if again not in 'да':
            print("До новых встреч!")
            break
end()
