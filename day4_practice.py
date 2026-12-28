# 1. Positive or Negative
n = int(input("Enter a number: "))
if n >= 0:
    print("Positive")
else:
    print("Negative")

# 2. Even or Odd
n = int(input("Enter a number: "))
if n % 2 == 0:
    print("Even")
else:
    print("Odd")

# 3. Largest of Two Numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
if a > b:
    print("Largest:", a)
else:
    print("Largest:", b)

# 4. Print numbers from 1 to 10
for i in range(1, 11):
    print(i)

# 5. Sum of numbers from 1 to 10
total = 0
for i in range(1, 11):
    total += i
print("Sum:", total)
