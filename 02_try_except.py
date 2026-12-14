# Exception Handling in Python
# Part 2: try, except, else, finally and raise

# The code in which an error can occur is written inside the try block.
# If an error occurs, the except block handles it.
# The else block runs only when no error occurs.
# The finally block always runs.

def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("  Error: division by zero is not allowed.")
        return None
    except TypeError:
        print("  Error: only numbers can be divided.")
        return None
    else:
        print("  No error occurred.")
        return result
    finally:
        print("  Finally block executed.")


print("Test 1: divide(10, 2)")
print("  Result:", divide(10, 2))

print("\nTest 2: divide(10, 0)")
print("  Result:", divide(10, 0))

print("\nTest 3: divide(10, 'abc')")
print("  Result:", divide(10, "abc"))


print("\nHandling multiple exceptions in one except block")
print("-" * 40)
for text in ["25", "abc", ""]:
    try:
        number = int(text)
        print(f"  '{text}' converted to integer: {number}")
    except (ValueError, TypeError) as e:
        print(f"  '{text}' is invalid. Error: {e}")


print("\nAsking again until the input is valid")
print("-" * 40)
# In a real program use: value = input("Enter your age: ")
# Here a list of sample inputs is used so the program runs without typing.
sample_inputs = ["abc", "-5", "21"]
for value in sample_inputs:
    try:
        age = int(value)
        if age < 0:
            raise ValueError("age cannot be negative")   # raise an exception manually
        print(f"  Age accepted: {age}")
        break
    except ValueError as e:
        print(f"  Invalid input '{value}': {e}. Try again.")
