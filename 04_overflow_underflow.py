# Exception Handling in Python
# Part 4: Overflow and Underflow

import math
import sys
import decimal

# Overflow  : the result is too large for the data type to store.
# Underflow : the result is too close to zero for the data type to store.

print("OVERFLOW")
print("-" * 50)

# math.exp() with a very large value raises OverflowError.
try:
    print(math.exp(1000))
except OverflowError as e:
    print("math.exp(1000)  -> OverflowError:", e)

# The power operator on floats also raises OverflowError.
try:
    print(2.0 ** 10000)
except OverflowError as e:
    print("2.0 ** 10000    -> OverflowError:", e)

# Multiplying floats does not raise an error. The result becomes inf.
print("1e308 * 10      ->", 1e308 * 10)

# Python integers have no fixed size, so integer overflow does not happen.
print("2 ** 200        ->", 2 ** 200)


def safe_power(base, exponent):
    # Returns infinity instead of crashing when overflow occurs.
    try:
        return base ** exponent
    except OverflowError:
        return float("inf")


print("safe_power(10.0, 400) ->", safe_power(10.0, 400))

print()
print("UNDERFLOW")
print("-" * 50)

# For floats, a very small result silently becomes 0.0 (no exception).
print("1e-320 * 1e-10  ->", 1e-320 * 1e-10)
print("math.exp(-1000) ->", math.exp(-1000))

# The decimal module can raise exceptions for underflow and overflow.
# A small exponent range is set so the limit is easy to cross.
context = decimal.Context(prec=5, Emin=-10, Emax=10,
                          traps=[decimal.Underflow, decimal.Overflow])

try:
    context.multiply(decimal.Decimal("1E-9"), decimal.Decimal("1E-9"))
except decimal.Underflow:
    print("Decimal 1E-9 * 1E-9 -> decimal.Underflow raised")

try:
    context.multiply(decimal.Decimal("1E8"), decimal.Decimal("1E8"))
except decimal.Overflow:
    print("Decimal 1E8 * 1E8   -> decimal.Overflow raised")

print()
print("Limits of float in Python")
print("-" * 50)
print("Largest float  :", sys.float_info.max)
print("Smallest float :", sys.float_info.min)
