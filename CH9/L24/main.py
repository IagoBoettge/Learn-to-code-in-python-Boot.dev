def filter_messages(messages):
    dang_occurences = []
    filtered_msgs = []
    for current_msg in messages:
        filtered_words = []
        dang_counter = 0

        for word in current_msg.split(): 

            if word == "dang":
                dang_counter += 1
            else:
                filtered_words.append(word)
        
        filtered_msgs.append(" ".join(filtered_words))
        dang_occurences.append(dang_counter)

    return filtered_msgs, dang_occurences

                 

    
        
        




   