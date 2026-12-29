# 1. Accept a string and display its length, first character, last character, uppercase and lowercase versions.

text = input("Enter a string: ")

print("Length:", len(text))

if text:
    print("First character:", text[0])
    print("Last character:", text[-1])
else:
    print("First character:", "(empty string)")
    print("Last character:", "(empty string)")

print("Uppercase:", text.upper())
print("Lowercase:", text.lower())


# 2.Accept a string and reverse it using slicing.

text = input("Enter a string to reverse: ")
print("Reversed string:", text[::-1])


# 3. Check whether a string is the same forwards and backwards, ignoring capitalization.

text = input("Enter a string to check: ")

normalized_text = text.casefold()

if normalized_text == normalized_text[::-1]:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")

# 4. Accept a string and count vowels, consonants and digits using a loop.

text = input("Enter a string to count vowels, consonants and digits: ")

vowel_count = 0
consonant_count = 0
digit_count = 0

for character in text:
    if character.lower() in "aeiou":
        vowel_count += 1
    elif character.isalpha():
        consonant_count += 1
    elif character.isdigit():
        digit_count += 1

print("Vowels:", vowel_count)
print("Consonants:", consonant_count)
print("Digits:", digit_count)


# 5.Accept a user's name and email. Remove unnecessary surrounding spaces, convert the name to title case and email to lowercase.

name = input("Enter your name: ").strip()
email = input("Enter your email: ").strip()

name = name.title()
email = email.lower()

print("Name:", name)
print("Email:", email)