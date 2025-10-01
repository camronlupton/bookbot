from stats import get_book_text
from stats import get_num_words
from stats import count_character_usage
from stats import sort_dictionary 
import sys


def main(filepath):
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    filepath = sys.argv[1]
    msg_word_count = get_num_words(filepath)
    unsorted_chars = count_character_usage(filepath)
    sorted_chars = sort_dictionary(unsorted_chars)
    msg_divider = ["============ BOOKBOT ============",
               "----------- Word Count ----------",
               "--------- Character Count -------",
               "============= END ==============="]
    
    print(msg_divider[0])
    print(f"Analyzing book found at {filepath}...")
    print(msg_divider[1])
    print(msg_word_count)
    print(msg_divider[2])
    for char in sorted_chars:
        print(f"{char["char"]}: {char["num"]}")
    print(msg_divider[3])


main(" ")
