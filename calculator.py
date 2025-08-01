# Simple calculator program

# Step 1: Get user inputs
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Step 2: Get the operation
operation = input("Enter operation (+, -, *, /): ")

# Step 3: Perform the operation
if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Error! Division by zero."
else:
    result = "Invalid operation."

# Step 4: Output the result
print("Result:", result)
