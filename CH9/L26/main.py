def check_ingredient_match(recipe, inventory):
    missing_itens = []
    itemObtido = 0
    for item in recipe:
       
        if item in inventory:
            itemObtido +=1
        if item not in inventory:
            
            missing_itens.append(item)
        percentagem = itemObtido / len(recipe) * 100
    return percentagem, missing_itens        







    
    
