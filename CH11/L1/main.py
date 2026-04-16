def remove_duplicates(spells):
    conjunto = set()
    unique_spells = []
    for spell in spells:
        if spell not in conjunto:
            conjunto.add(spell)
            unique_spells.append(spell)
            
    return unique_spells
