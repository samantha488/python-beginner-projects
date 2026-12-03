import random 

while True:
    secret_number=random.randint(1,20)
    attempts=5
    print("welcome to the number guessing game!")
    print("you will have to guess a number between 1 and 20")

    for i in range(attempts):
         guess=int(input("guess anumber and enter here:"))

         if guess==secret_number:
              print("hurray you got it !")
         elif guess>secret_number:
              print("too high try lower")
         else:
              print("too lower try higher")

    else:
         print("game over!")
         print("the secret number was",secret_number)

    play_again=input("do you wanna play again yes/no?").lower()

    if play_again!="yes":
         print("thanks for playing")
         break
         


         
