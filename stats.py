def get_num_words(file_contents):
    list_words = file_contents.split()
    num_words = len(list_words)
    return num_words

def get_characters(file_contents):
    chars = {}
    for char in file_contents:
        if(char == " "): continue

        lower = char.lower()
        if(lower not in chars):
            chars[lower] = 1
        else:
            chars[lower] += 1

    char_list = []
    for key, value in chars.items():
        char_list.append({"name": key, "num": value})

    char_list.sort(reverse=True, key=sort_on)

    return char_list

def sort_on(items):
    return items["num"]