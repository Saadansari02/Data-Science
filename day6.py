# what is string
name = "Saad"
college = 'Engineering College'
course = "Data Science"

print(name)
print(college)
print(course)
print(type(name))

# string indexing
word = "PYTHON"

print(word[0])
print(word[2])
print(word[-1])
print(word[-3])

# string slicing
# string[start : stop : step]

word = "PYTHON"

print(word[0:3])
print(word[2:5])
print(word[:4])
print(word[2:])
print(word[::-1])

#string operations

# concatenation(+)
# Combining two or more strings.
first = "Data"
second = "Science"

print(first + " " + second)

# repetition(*)
word = "Python "

print(word * 3)


# Length function
word = "python"
print(len(word))


# Membership operators
text = "Data Science"

print("Data" in text)
print("Java" not in text)

# string methods
text = "data science"

print(text.upper())
print(text.lower())
print(text.capitalize())
print(text.title())
print(text.replace("data", "computer"))
print(text.count("a"))
print(text.find("science"))
print(text.split())

# string immutable
# incorrect
word = "Python"
word[0] = "J"

# correct
word = "python"
word = "j" + word[1:]
print(word)


# string with loops
word = "Python"

for ch in word:
    print(ch)

    # Example

text = input("Enter a string: ")
count = 0

for ch in text.lower():
    if ch in "aeiou":
        count += 1

print("Number of vowels:", count)

# Application in Data Science

name = "  MOHAMMAD SAAD  "

clean_name = name.strip().title()

print(clean_name)
