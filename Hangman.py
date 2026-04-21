import random
from hangman_words import Word_List
from hangman_art import stages, logo

lives = 5
print(logo)

word = random.choice(Word_List)
print(word)

placeholder = "_" * len(word)
print(placeholder)

game_over = False
correct_letters = []

while not game_over:
    print(f"********************************{lives}/6 LIVES LEFT********************************")
    guess_letter = input("Guess the letter: ").lower()

    # NEW: repeated guess check
    if guess_letter in correct_letters:
        print(f"you've already guesed this letter: {guess_letter}")

        # print("You already guessed this letter!")
        # continue

    display = ""

    for letter in word:
        if letter == guess_letter:
            display += letter
            correct_letters.append(letter)
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"

    print(display)

    # WRONG GUESS
    if guess_letter not in word:
        lives -= 1
        print(f"you guessed {guess_letter}, that's not in the word. You lose a life.")
        #print(f"Wrong guess! Lives left: {lives}")

        if lives == 0:
            game_over = True
            print(f"********************************IT WAS {word}!YOU LOSE********************************")

    # WIN CONDITION
    if "_" not in display:
        game_over = True
        print("********************************YOU WIN🎉********************************")

    print(stages[lives])