# Assignment

# 1.Print numbers from 1 to 20 using a for loop.
for i in range(1, 21):
    print(i)

# 2.Print all even and odd numbers from 1 to 50 using a loop and conditions.
for i in range(1, 51):
    if i % 2 == 0:
        print(f"{i} is even")
    else:
        print(f"{i} is odd")


# 3.Accept a number from the user and print its multiplication table up to 10 using an f-string.
num = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{num} * {i} = {num * i}")


# 4.Accept a positive number n and calculate the sum of numbers from 1 to n using a while loop.
n = int(input("Enter a positive number: "))
sum = 0
i = 1
while i <=n:
    sum += i
    i += 1
print(f"The sum of numbers from 1 to {n} is: {sum}")

# 5.Accept a nonnegative integer and calculate its factorial using a for loop.
n = int(input("Enter a nonnegative integer: "))
fact = 1
for i in range(1, n + 1):
    fact *= i
print(f"The factorial of {n} is: {fact}")