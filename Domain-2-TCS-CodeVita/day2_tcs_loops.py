# TCS CodeVita - Five Loop Exercises

# Exercise 1: Print numbers from 1 to 10
print("Exercise 1: Numbers from 1 to 10")
for i in range(1, 11):
    print(i)


# Exercise 2: Print even numbers from 1 to 20
print("\nExercise 2: Even numbers from 1 to 20")
for i in range(2, 21, 2):
    print(i)


# Exercise 3: Find the sum of numbers from 1 to N
print("\nExercise 3: Sum of numbers")
n = int(input("Enter a number: "))
total = 0

for i in range(1, n + 1):
    total += i

print("Sum:", total)


# Exercise 4: Print the multiplication table
print("\nExercise 4: Multiplication table")
num = int(input("Enter a number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)


# Exercise 5: Find the factorial of a number
print("\nExercise 5: Factorial")
num = int(input("Enter a number: "))
factorial = 1

for i in range(1, num + 1):
    factorial *= i

print("Factorial:", factorial)