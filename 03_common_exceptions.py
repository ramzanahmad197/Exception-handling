# Exception Handling in Python
# Part 3: Common built-in exceptions

import os


def show(name, function):
    # Runs the function and prints the exception that it raises.
    try:
        function()
    except Exception as e:
        print(f"{name:<20} -> {type(e).__name__}: {e}")


def zero_division():
    print(5 / 0)

def value_error():
    int("hello")

def type_error():
    print("age: " + 20)

def index_error():
    numbers = [1, 2, 3]
    print(numbers[10])

def key_error():
    student = {"name": "Ali"}
    print(student["roll_no"])

def file_not_found():
    open("missing_file.txt")

def name_error():
    print(undefined_variable)

def attribute_error():
    x = 10
    x.append(5)

def import_error():
    import no_such_module


print("Common exceptions")
print("-" * 60)
show("ZeroDivisionError", zero_division)
show("ValueError", value_error)
show("TypeError", type_error)
show("IndexError", index_error)
show("KeyError", key_error)
show("FileNotFoundError", file_not_found)
show("NameError", name_error)
show("AttributeError", attribute_error)
show("ModuleNotFoundError", import_error)

print()
print("Exception hierarchy (parent class of each exception)")
print("-" * 60)
print("ZeroDivisionError ->", ZeroDivisionError.__mro__[1].__name__)
print("FileNotFoundError ->", FileNotFoundError.__mro__[1].__name__)
print("KeyError          ->", KeyError.__mro__[1].__name__)
print("ValueError        ->", ValueError.__mro__[1].__name__)

print()
print("File handling with try, except and finally")
print("-" * 60)
filename = "sample.txt"
try:
    with open(filename, "w") as f:
        f.write("Exception handling assignment")
    with open(filename, "r") as f:
        print("File content:", f.read())
except OSError as e:
    print("File error:", e)
finally:
    # The temporary file is removed whether an error occurred or not.
    if os.path.exists(filename):
        os.remove(filename)
        print("Temporary file deleted.")
