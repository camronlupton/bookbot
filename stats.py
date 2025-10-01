testFilepath = "books/frankenstein.txt"

def get_num_words(filepath):
    text = get_book_text(filepath)
    word_list = text.split()   
    word_count = len(word_list)
    #print(f"Found {word_count} total words")
    return (f"Found {word_count} total words")

def get_book_text(filepath):
    with open(filepath) as raw_contents:
        contents = raw_contents.read()
    return contents

def count_character_usage(filepath):
    bookText = get_book_text(filepath).lower()
    library = {}
    for character in bookText:
        if character in library:
            library[character] += 1
        else:
            library[character] = 1
    ##print(library)   
    return library


def find_key(dict_item):
    return dict_item["num"]

def sort_dictionary(dictionary):
    processed_dicitonary = []
    ## process dictionary ({a: 24} --> {char: a, num:24})
    for element in dictionary:
        processed_dicitonary.append({"char" : element , "num" : dictionary[element]})
    processed_dicitonary.sort(reverse=True, key=find_key)
    ##print(processed_dicitonary)
    return processed_dicitonary


sort_dictionary(count_character_usage(testFilepath))