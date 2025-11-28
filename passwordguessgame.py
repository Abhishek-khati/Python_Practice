import random

easy=['apple','pencil','ball','book']
medium=['eraser','attend','quality','class']
hard=['expression','uttarakhand','boroplus','lamborgini']

print("=====WELCOME TO THE PASSWORD GUESSING GAME=====")

score = 0

while True:
    attempt = 0   

    print("Here are three levels for this game:(easy/medium/hard)")
    level=input("enter level:  ").lower().strip()

    if level=="easy":
        attempts_allowed = 10
        secret=random.choice(easy)
    elif level== "medium":
        attempts_allowed = 5
        secret=random.choice(medium)
    elif level=="hard":
        attempts_allowed = 3
        secret=random.choice(hard)
    else:
        print("?INVALID CHOICE → Redirected to easy level")
        attempts_allowed = 10
        secret=random.choice(easy)

    
    while True:
        attempt += 1
        if attempt > attempts_allowed:
            print(f"Sorry, you used all attempts. Correct password: {secret}")
            break

        guess = input("Enter your password: ").lower().strip()

        if guess == secret:
            print(f"Congratulations! You guessed it in {attempt} attempts.")
            if level=="easy": score+=10
            elif level=="medium": score+=15
            else: score+=30

            break  
        hint = ""
        for i in range(len(secret)):
            if i<len(guess) and secret[i]==guess[i]:
                hint += guess[i]
            else:
                hint += "_"
        print(hint)

    # ASK TO RESTART
    d = input("Do you want to continue (y/n)? ").lower().strip()
    if d != "y":
        break
print(f"Your total score is: {score}")