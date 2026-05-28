import random

rand_number = random.randint(1, 100)
game_run = True
game_attempt = 0
attempt_limit = 0


# number high or low checker
def check_user_guess(user_guessed, attempts):
    # low
    if rand_number > user_guessed:
        update_attempt = attempts + 1
        return "low", update_attempt
    # high
    elif rand_number < user_guessed:
        update_attempt = attempts + 1
        return "high", update_attempt


# difficulty choosen function
def game_harness(hardness):
    if hardness == "easy":
        return 10
    elif hardness == "hard":
        return 5


print("guess a number 1-100")
choose_hardness = input("Choose easy or hard :").lower()
attempt_limit = game_harness(hardness=choose_hardness)
while game_run:
    if attempt_limit == game_attempt:
        game_run = False
        print("no more try left")
    elif attempt_limit > game_attempt:
        print(f"you have {attempt_limit - game_attempt} total")
        user_guess = int(input("Enter your guess:"))
        if user_guess <= 100 and user_guess > 0:
            if rand_number == user_guess:
                game_run = False
                print("game is over, you guessed correct")
                break
            else:
                message, my_update_attempt = check_user_guess(user_guessed=user_guess, attempts=game_attempt)
            if message == 'low':
                game_attempt = my_update_attempt
                print(f"your guess is {message}")
            elif message == 'high':
                game_attempt = my_update_attempt
                print(f"your guess is {message}")
        else:
            print("error #404 number range 1-100 ")
    else:
        game_run = False
