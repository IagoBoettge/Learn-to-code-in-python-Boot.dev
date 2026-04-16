def find_missing_ids(first_ids, second_ids):
    novo1 = set(first_ids)
    novo2 = set(second_ids)
    return novo1 - novo2
