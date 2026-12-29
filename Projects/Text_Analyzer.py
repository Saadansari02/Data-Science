# This project combines strings, loops, conditional statements and variables.

text = input("Enter a sentence: ")

vowels = 0
consonants = 0
digits = 0
spaces = 0

for ch in text.lower():
    if ch in "aeiou":
        vowels += 1
    elif ch.isalpha():
        consonants += 1
    elif ch.isdigit():
        digits += 1
    elif ch == " ":
        spaces += 1

print("Total characters:", len(text))
print("Total words:", len(text.split()))
print("Vowels:", vowels)
print("Consonants:", consonants)
print("Digits:", digits)
print("Spaces:", spaces)