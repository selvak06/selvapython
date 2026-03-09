game_level = 10
enemies = ["Skeleton", "Zombie", "Alien"]


def create_enemy(level):
    new_enemy = ""
    if game_level < level:
        new_enemy = enemies[0]

    print(f"new_enemy is: {new_enemy}")

create_enemy(11)
