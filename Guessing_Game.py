Secret_Word = "Welcome EveryBody"
Guess = ""
guess_count = 0
guess_limit = 3
out_of_guesses = False


while Guess != Secret_Word and not out_of_guesses:
    if guess_count < guess_limit:

        Guess = input("Enter Guess: ")
        guess_count += 1
    else:

        out_of_guesses = True
    

if out_of_guesses:
    print("You lose out of Guess.")
else:


    print("Congratulations, You Win")