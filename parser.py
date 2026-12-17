import re

#Numbers to digit
NUMBER_WORDS = {
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
    "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
    "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14,
    "fifteen": 15, "sixteen": 16, "seventeen": 17, "eighteen": 18,
    "nineteen": 19, "twenty": 20, "twenty-one": 21, "twenty-two": 22,
    "twenty-three": 23, "twenty-four": 24, "twenty-five": 25
}

def normalize_text(text):
    """Convert text to lowercase and replace number words with digits."""
    text = text.lower().strip()
    for word, num in NUMBER_WORDS.items():
        text = text.replace(word, str(num))
    # Convert "chapter 3 verse 16" -> "3:16"
    text = text.replace("chapter", "").replace("verse", ":").replace("verses", ":")
    text = text.replace("  ", " ")
    return text

def parse_reference(text):
    """
    Extracts book, chapter, verse from formal references.
    Examples: "John 3:16", "Psalm 23:1", "1 John 2:3"
    """
    normalized = normalize_text(text)
    
    # Pattern: Optional number + Book Name + Chapter : Verse
    pattern = r"(?:(\d)\s*)?([a-z]+)\s+(\d+)\s*:\s*(\d+)"
    match = re.search(pattern, normalized)
    
    if not match:
        return None
    
    prefix, book, chapter, verse = match.groups()
    
    # Capitalize book name properly
    book = book.capitalize()
    if prefix:
        book = f"{prefix} {book}"
    # Special case for Psalms
    if book.lower() == "psalm":
        book = "Psalm"
    
    key = f"{book} {chapter}:{verse}"
    return {
        "book": book,
        "chapter": int(chapter),
        "verse": int(verse),
        "key": key
    }

if __name__ == "__main__":
    tests = [
        "John 3:16",
        "Let's turn to John chapter three verse sixteen",
        "Psalm 23 verse 1",
        "First John 2:3"
    ]
    for t in tests:
        print(f"Input: {t} -> {parse_reference(t)}")