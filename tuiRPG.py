import random

def roll_damage(min_dmg, max_dmg):
    return random.randint(min_dmg, max_dmg)

player = {
    "hp": 100,
    "max hp": 100,
    "potions": 3
}
enemies = [
    {"name": "Goblin Scout", "hp": 50, "dmg": 10},
    {"name": "Wild Beast", "hp": 75, "dmg": 17},
    {"name": "Armoured Knight", "hp": 100, "dmg": 20}
]

for enemy in enemies:
    if player["hp"] <= 0:
        print("You have been defeated! Game Over.")
        break

    print("\n==============================")
    print("A new enemy has appeared! Enemy Name:", enemy["name"], "Enemy HP:", enemy["hp"])

    while player["hp"] > 0 and enemy["hp"] > 0:
        print("\nYour HP:", player["hp"], "Enemy HP:", enemy["hp"])
        move = input("Choose your move! (attack/heal/heavy): ")
        if move == "attack":
            dmg = roll_damage(20, 40)
            enemy["hp"] -= dmg
            print("you slashed the enemy! enemy hp is now", enemy["hp"])
        elif move == "heavy":
            if random.randint(1, 100) <= 50:  # 50% chance to hit
                dmg = roll_damage(40, 60)
                enemy["hp"] -= dmg
                print("you performed a heavy attack on the enemy! enemy hp is now", enemy["hp"])
            else:
                print("Your heavy attack missed!")
        elif move == "heal":
            if player["potions"] > 0:
                player["potions"] -= 1
                player["hp"] += 20
                if player["hp"] > player["max hp"]:
                    player["hp"] = player["max hp"]
                print("you healed yourself! Your HP is now", player["hp"])
                print("Potions left:", player["potions"])
            else:
                print("You have no potions left! You cannot heal.")
        else:
            print("Invalid move! You lost your turn.")

        if enemy["hp"] > 0:
            player["hp"] -= enemy["dmg"]
            print("The enemy attacked you! Your HP is now", player["hp"])

    if player["hp"] <= 0:
        print("You have been defeated by the enemy!")
    elif enemy["hp"] <= 0:
        print("Congratulations! You have defeated the enemy!")
        
        if player["hp"] > 0:
            print("You have", player["hp"], "HP left. Prepare for the next enemy!")
    
if player["hp"] > 0:
    print("\nYou have defeated the dungeon! Congratulations!")

                        

                
