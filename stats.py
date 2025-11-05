def count_words(text):
    words = text.split()
    return len(words)

def count_characters(text):
    character_counts = {}
    for char in text.lower():
        if char.isalpha():
            character_counts[char] = character_counts.get(char, 0) + 1
    return character_counts

def sort_on(items):
    return items["num"]

def sort_characters(character_counts):
    items = [{"char": char, "num": count} for char, count in character_counts.items()]
    return sorted(items, reverse=True, key=sort_on)