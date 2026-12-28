

# Exercise 1: Positive, Negative, or Zero (if-elif-else)
num = -7
if num > 0:
    print(f"Ex 1: {num} is Positive")
elif num < 0:
    print(f"Ex 1: {num} is Negative")
else:
    print(f"Ex 1: {num} is Zero")

# Exercise 2: Largest of Three Numbers (if-elif-else)
a, b, c = 15, 42, 28
if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c
print(f"Ex 2: Largest among ({a}, {b}, {c}) is {largest}")

# Exercise 3: Check Leap Year (conditionals)
year = 2024
is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
print(f"Ex 3: {year} is {'a Leap Year' if is_leap else 'not a Leap Year'}")

# Exercise 4: Print Fibonacci Series up to N terms (for loop)
n_terms = 7
f1, f2 = 0, 1
fib = []
for _ in range(n_terms):
    fib.append(f1)
    f1, f2 = f2, f1 + f2
print(f"Ex 4: First {n_terms} Fibonacci numbers: {fib}")

# Exercise 5: Reverse a Number (while loop)
original = 12345
temp = original
reversed_num = 0
while temp > 0:
    reversed_num = reversed_num * 10 + (temp % 10)
    temp //= 10
print(f"Ex 5: Reverse of {original} is {reversed_num}")