import json

with open("python_syntax.json") as f:
    data = json.load(f)

def search(word):
    word = word.strip().lower()
    matches = []
    for category, entries in data.items():
        for name, syntax in entries.items():
            if name.lower() == word:
                matches.append(syntax)
    return matches

def main():
    print("Python syntax lookup (type 'quit' to exit)")
    while True:
        word = input("\nKeyword: ").strip()
        if word.lower() in ("quit", "exit", "q"):
            break
        if not word:
            continue
        matches = search(word)
        if matches:
            print(matches)
        else:
            print(f"'{word}' not found.")

main()