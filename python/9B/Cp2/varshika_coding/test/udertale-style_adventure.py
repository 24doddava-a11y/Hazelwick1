import random
hp = 20
enemy_hp = 15

print("A lonely skeleton blocks your path")
choice = input("Fight or Act... ").upper()
if choice == "FIGHT":
    while enemy_hp > 0 or hp > 0 or choice2 == "FIGHT":
        print("Your HP:", hp, " Enemy HP:", enemy_hp)
        damage = random.randint(2, 6)
        enemy_hp = enemy_hp - damage
        print("You hit for", damage)
        hit = random.randint(1, 4)
        hp = hp - hit
        print("The skeleton hits you for", hit)
        choice2 = input("Fight or Spare... ").upper()
        if choice2 == "SPARE":
            print("The Skeleton forgives you and warns others.")
            print("You continue your journey with guilt ")
            break
    if enemy_hp <= 0:
        print("The Skeleton is defeated. ")
        print("You become feared throughout the Underground.")
    elif hp <= 0:
        print("You lose")
elif choice == "ACT":
    print("A. Compliment the Skeleton")
    print("B. Tell a Joke")
    choice2 = input("A or B? ").upper()
    if choice2 == "A":
        print("The Skeleton becomes your friend.")
        print("You SPARE each other and travel together.")
    elif choice2 == "B":
        print("The Skeleton laughs and lets you pass.")
        print("You leave peacefully and gain a new ally")