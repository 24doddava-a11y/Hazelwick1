import random
RPS = ["Rock","Paper","Scissors"]
points = 0
while points < 1:
    random = random.randint(0,2)
    RPS = [random]
    rps = input("Rock, Paper, Scissors or shoot... ")
    if rps == RPS:
        print(RPS)
        print("draw")
    elif rps != RPS:
        if rps == "rock" and  RPS == "Paper":
            print(RPS)
            print("You lose")
        elif rps == "paper" and  RPS == "Rock":
            print(RPS)
            print("You win")
            points+= 1
        elif rps == "paper" and  RPS == "Scissors":
            print(RPS)
            print("You lose")
        elif rps == "scissors" and  RPS == "paper":
            print(RPS)
            print("You win")
            points+= 1
        elif rps == "scissors" and  RPS == "Rock":
            print(RPS)
            print("You win")
            points+= 1
        elif rps == "rock" and  RPS == "Scissors":
            print(RPS)
            print("You lose")