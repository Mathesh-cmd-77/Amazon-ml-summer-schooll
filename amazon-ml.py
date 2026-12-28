# Week 1: Variables, Data Types, Conditionals, and Loops

print("--- Variables & Data Types ---")
student_name = "Mathesh Kumar R"
semester = 4
cgpa_target = 8.5
is_ready = True
print(f"Name: {student_name} ({type(student_name).__name__})")
print(f"Semester: {semester} ({type(semester).__name__})")
print(f"Target: {cgpa_target} ({type(cgpa_target).__name__})")
print(f"Ready: {is_ready} ({type(is_ready).__name__})\n")

print("--- Exercise 1: Even or Odd Check ---")
num = 27
print(f"{num} is {'Even' if num % 2 == 0 else 'Odd'}\n")

print("--- Exercise 2: Largest of Three Numbers ---")
a, b, c = 14, 42, 29
if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c
print(f"Numbers: {a}, {b}, {c} -> Largest: {largest}\n")

print("--- Exercise 3: Sum of First N Natural Numbers ---")
n = 10
total = 0
for i in range(1, n + 1):
    total += i
print(f"Sum of first {n} natural numbers: {total}\n")

print("--- Exercise 4: Factorial of a Number ---")
fact_num = 5
factorial = 1
for i in range(1, fact_num + 1):
    factorial *= i
print(f"Factorial of {fact_num}: {factorial}\n")

print("--- Exercise 5: Prime Number Check ---")
check_num = 29
is_prime = check_num > 1
for i in range(2, int(check_num ** 0.5) + 1):
    if check_num % i == 0:
        is_prime = False
        break
print(f"{check_num} is {'Prime' if is_prime else 'Not Prime'}")