# hangman guessing game
import random

# 1. Keep this at the global level so any function can see it
hangman_chart = {
    0: (" ", " ", " "),
    1: ("o", " ", " "),
    2: ("o", "|", " "),
    3: ("o", "/|", " "),
    4: ("o", "/|\\", " "),
    5: ("o", "/|\\", "/"),
    6: ("o", "/|\\", "/\\")
}

def display_hangman(wrong_guessed):
    hangman = hangman_chart[wrong_guessed]
    for x in hangman:
        print(x)

# 2. Setup the game data
fruits = ["apple", "cherry", "papaya", "banana", "guava", "litchi", "mango", "kiwi", 
          "strawberry", "blueberry", "watermelon", "muskmelon", "avocado", "pomegranate", 
          "grapes", "orange", "peach", "pear", "pineapple"]

word = random.choice(fruits)
hint = ["_"] * len(word)
is_running = True

guessed = 0
wrong = 0  # Let's test it with 3 wrong guesses
stay_true=False
# 3. Now this call will actually work!
def display_hint(hintt):
    print(" ".join(hintt))
def add_ans(letter):
    pass
  
while is_running:
    display_hangman(wrong)
    display_hint(hint)
    guess= input("Enter a letter(fruit name) ") 
    for index,x in enumerate(word):
        if guess==x and word.count(guess)>1:
            hint[index]=guess
           
            stay_true= False
        elif guess==x:
           hint[index]=guess
           
           stay_true= False
           break  
        else:
             stay_true=True
             
   
    if stay_true==True:
         wrong+=1
         
    if "".join(hint)==word:
        print("hureayyou won")
        print("".join(hint))
        is_running=False
    if wrong==6:
       display_hangman(6)
       print("you lose! :(")
       print("The correct word was "+ word)
       is_running=False