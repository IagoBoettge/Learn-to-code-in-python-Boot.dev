def get_most_common_enemy(enemies_dict):
    if not enemies_dict:
        return
    
    most_common_enemy = float("-inf")

    for enemy in enemies_dict:
        enemy_occurences = enemies_dict[enemy]

        if enemy_occurences > most_common_enemy:
            most_common_enemy = enemy_occurences
            name = enemy

    return name
            

