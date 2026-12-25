
# PYTHON BASICS - OJT TASK 1

# 1. Variables
name = "Vedant"
age = 20

print("Name:", name)
print("Age:", age)

# 2. Data Types
number = 10
price = 25.5
message = "Hello Python"
is_student = True

print(type(number))
print(type(price))
print(type(message))
print(type(is_student))

# 3. Arithmetic Operators
a = 10
b = 5

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)

# 4. Input and Output
city = "Thane"
print("My city is:", city)

# 5. If-Else
marks = 75

if marks >= 40:
    print("Result: Pass")
else:
    print("Result: Fail")

# 6. For Loop
for i in range(1, 6):
    print(i)

# 7. While Loop
count = 1

while count <= 5:
    print(count)
    count += 1

# 8. List
fruits = ["Apple", "Mango", "Banana"]
print("Fruits:", fruits)

# 9. Dictionary
student = {
    "name": "Vedant",
    "age": 20
}

print("Student Name:", student["name"])

# 10. Function
def greet(name):
    return "Hello " + name

print(greet("Vedant"))
