import random
hp = 20
enemy_hp = 15
mercy = 0
while hp > 0 and enemy_hp > 0:
    print("Your HP:", hp, " Enemy HP:", enemy_hp)
    choice = input("FIGHT, ACT or SPARE? ").upper()
    if choice == "FIGHT":
        damage = random.randint(2, 6)
        enemy_hp = enemy_hp - damage
        print("You hit for", damage)
    # add elif for ACT and SPARE here...
    if enemy_hp > 0:
            hit = random.randint(1, 4)
            hp = hp - hit
            print("The monster hits you for", hit)