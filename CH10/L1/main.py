def get_character_record(name, server, level, rank):
    dic = {
        "name": name,
        "server": server,
        "level": level,
        "rank": rank,
        "id": name + "#" + server
    }
    return dic
