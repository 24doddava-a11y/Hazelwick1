shopping = ["milk","bread","baked beans","bananas","butter","battleships"]
item = int(input("Enter a number from 0-5: "))
if shopping[item] != shopping[5]:
    print("it is not",shopping[5])
else:
    print("it is",shopping[5])