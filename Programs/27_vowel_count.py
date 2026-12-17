try:
    filename = input("File name: ")
    with open(filename, encoding="utf-8") as file:
        text = file.read().lower()

    if not text.strip():
        raise ValueError("The file is empty.")

    counts = {}
    for vowel in "aeiou":
        counts[vowel] = text.count(vowel)
        print(vowel, ":", counts[vowel])
    print("Total vowels:", sum(counts.values()))

except FileNotFoundError:
    print("File not found.")
except ValueError as error:
    print(error)
