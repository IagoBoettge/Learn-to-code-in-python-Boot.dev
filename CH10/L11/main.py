def merge(dict1, dict2):
    dict3 = {}
    for nome in dict1:
        valor = dict1[nome]
        key = nome
        dict3[key] = valor
    for nome2 in dict2:
        valor2 = dict2[nome2]
        key2 = nome2
        dict3[key2] = valor2
    return dict3
