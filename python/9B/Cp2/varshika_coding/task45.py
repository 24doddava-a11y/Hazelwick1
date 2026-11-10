import random
n = random.randint(0,100)
g = 0
count = 0
while n != g and count < 10:
    g = int(input("guess the number from 1-100: "))
    if n == g:
        print("you are correct")
    elif g < n:
        print("too low")
        count += 1
    else:
        print("too high")
        count += 1

# not completed yet