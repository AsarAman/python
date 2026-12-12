from random import randint



def random_number_game():
    user_attempt = 7
   
    random_number = randint(1,50)

    while user_attempt > 0:
        try:
            user_number = int(input("Enter a guess: "))
            if user_number < 1 or user_number > 50:
                print("Please enter a number between 1 & 50")
                continue
            print("guess", user_number)
            user_attempt -= 1
            print("user attempts remaing", user_attempt)
        except ValueError:
            print("Please enter a valid guess: ")
            continue

        
       

        if random_number == user_number:
            print(f"Congrats you won! Computer guess {random_number} & your guess {user_number}")
            break
        elif random_number > user_number:
            print("Too low")
        elif random_number < user_number:
            print("Too high")
    else:
        print(f"You lost the number was {random_number}")    
    print(random_number)

random_number_game()
