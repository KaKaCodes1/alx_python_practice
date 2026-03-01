import random #To allow us to generate a random integer
while True: #To enable replaying after finishing
    secret_number = random.randint(1,10)
    attempts = 0
    while True: #To enable replaying if guess isn't correct
        guess = int(input("I'm thinking of a number between 1 and 10. Can you guess it? \n"))
        attempts += 1
        match guess:
            case x if x < secret_number:
                print("Nope, your guess is a bit low. Give it another shot!")
            case x if x > secret_number:
                print("Oops, your guess is a bit high. Try again!")
            case x if x == secret_number:
                print(f"Congratulations, you guessed it in {attempts} tries! The number is {secret_number}")
                break
    play_again = input("Do you want to play again? (yes/no): ").strip().lower()
    if play_again != "yes":
        print("Bye!")
        break


