# Exception Handling in Python
# Part 1: Types of errors (Syntax error, Logic error, Runtime error)

print("1) SYNTAX ERROR")
print("-" * 40)
# A syntax error happens when the code breaks Python's grammar rules.
# The program does not run at all. To show it safely, the faulty
# code is kept inside a string and compiled.
faulty_code = "print('Hello'"          # closing bracket is missing
try:
    compile(faulty_code, "<string>", "exec")
except SyntaxError as e:
    print("Code  :", faulty_code)
    print("Error : SyntaxError -", e.msg)

print()
print("2) LOGIC ERROR")
print("-" * 40)
# A logic error does not stop the program, but the output is wrong
# because the logic written by the programmer is wrong.
marks = [80, 90, 70]
wrong_average = sum(marks) / 2              # wrong: there are 3 subjects
correct_average = sum(marks) / len(marks)   # correct
print("Marks           :", marks)
print("Wrong average   :", wrong_average)
print("Correct average :", correct_average)

print()
print("3) RUNTIME ERROR (EXCEPTION)")
print("-" * 40)
# A runtime error occurs while the program is running.
# In Python, a runtime error is called an exception.
# Without handling, the program would crash here.
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print("Exception type    :", type(e).__name__)
    print("Exception message :", e)
    print("The exception was handled, so the program continues.")
