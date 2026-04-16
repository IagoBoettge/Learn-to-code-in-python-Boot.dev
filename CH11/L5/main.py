def count_vowels(text):
    set_vowels = {'a','A','e','E','i','I','o','O','u','U'}
    counter = 0
    novo_set = set()
    for characters in text:
        if characters in set_vowels:
            counter+=1
            novo_set.add(characters)
    return counter, novo_set
