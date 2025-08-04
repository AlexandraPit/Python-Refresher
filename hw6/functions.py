# 1. Custom calculator function
def calculate(*args, operation='+'):
    if not args:
        return 0
    result = args[0]
    if operation == '+':
        for num in args[1:]:
            result += num
    elif operation == '-':
        for num in args[1:]:
            result -= num
    elif operation == '*':
        for num in args[1:]:
            result *= num
    elif operation == '/':
        try:
            for num in args[1:]:
                result /= num
        except ZeroDivisionError:
            return "Error: Division by zero"
    else:
        return "Error: Unsupported operation"
    return result

# Example usage:
print(calculate(2, 3, 4, operation='*'))  # 24
print(calculate(10, 0, operation='/'))    # Error: Division by zero
print(calculate(operation='-'))           # 0

# 2. Sort students by score using lambda
names = ["Lucas", "Nataly", "Megi", "Maria", "Steven"]
scores = [85, 92, 78, 81, 67]

students = list(zip(names, scores))
filtered_sorted = sorted(
    filter(lambda x: x[1] >= 80, students),
    key=lambda x: x[1],
    reverse=True
)

for name, score in filtered_sorted:
    print(f"{name}: {score}")

# 3. Validate age input
def check_age(age_input):
    try:
        if age_input == '':
            raise ValueError("Input is empty.")
        age = int(age_input)
        if age < 0 or age > 120:
            raise ValueError("Age must be between 0 and 120.")
        print(f"Valid age: {age}")
    except ValueError as ve:
        print(f"ValueError: {ve}")
    except TypeError as te:
        print(f"TypeError: {te}")
    finally:
        print('Validation complete')

# Test cases
check_age("25")      # Valid
check_age("-5")      # Negative
check_age("abc")     # Not a number
check_age("")        # Empty
check_age("150")     # Too high