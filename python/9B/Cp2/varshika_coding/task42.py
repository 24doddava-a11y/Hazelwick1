import random
n = random.randint(0,100)
g = 0
count = 0
while(True):
    g = int(input("guess the number from 1-100: "))
    if n == g:
        print("you are correct")
        break
    elif g < n:
        print("too low")
        count += 1
    else:
        print("too high")
        count += 1
    if count == 10:
        break