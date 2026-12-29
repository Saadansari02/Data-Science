# for loop
for i in range(1, 6):
    print(i)


# range() function
# range(start, stop, step)

for i in range(2, 11, 2):
    print(i)


# while loop
i = 1

while i <= 5:
    print(i)
    i += 1

# break statement
for i in range(1, 6):
    if i == 3:
        break
    print(i)


# continue statement
for i in range(1, 6):
    if i == 3:
        continue
    print(i)


# nested loops
for i in range(1, 4):
    for j in range(1, 3):
        print(i, j)