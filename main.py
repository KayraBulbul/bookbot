from stats import count_words
from stats import count_characters
from stats import sort_characters
import sys

if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
    
book_path = sys.argv[1]

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

def main():
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    text = get_book_text(book_path)
    num_words = count_words(text)
    print(f"Found {num_words} total words")
    print("----------- Character Count ----------")
    characters = count_characters(text)
    sorted_characters = sort_characters(characters)
    for item in sorted_characters:
        print(f"{item['char']}: {item['num']}")
    print("============= END ===============")

main()
