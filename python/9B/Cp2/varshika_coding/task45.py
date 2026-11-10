import random
n = random.randint(0,100)
g = 0
count = 0
if count in range(0,9):
    g = int(input("guess the number from 1-100: "))
    if n == g:
        print("you are correct")
    elif g < n:
        print("too low")
    else:
        print("too high")

# not completed yet