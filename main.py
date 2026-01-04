import sys
from stats import get_num_words, get_characters

if(len(sys.argv) <= 1): 
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

location = sys.argv[1]

with open(location) as f:
    file_contents = f.read()

num_words = get_num_words(file_contents)
char_list = get_characters(file_contents)

print("============ BOOKBOT ============")
print(f"Analyzing book found at {location}...")
print("----------- Word Count ----------")
print(f"Found {num_words} total words")
print("--------- Character Count -------")
for char in char_list:
    print(char["name"] + ": " + str(char["num"]))