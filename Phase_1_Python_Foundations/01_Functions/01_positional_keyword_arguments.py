"""
Topic: Positional and keyword arguments

Key ideas:
- Positional arguments are matched to parameters by their order.
- Keyword arguments are matched by parameter name.
- Positional arguments may come before keyword arguments in a call.
- Positional arguments cannot follow keyword arguments.
"""


# 1. Positional arguments
def introduce(name, age, city):
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"City: {city}")


introduce("Samir", 21, "Kolkata")

# The same positions with different values produce different mappings.
introduce("Kolkata", 21, "Samir")


# 2. Keyword arguments
def calculate_bill(item, price, quantity):
    total = price * quantity
    print(f"{item}: Rs. {total}")


calculate_bill(item="Laptop", price=50000, quantity=2)

# Keyword arguments can be supplied in a different order.
calculate_bill(quantity=2, item="Laptop", price=50000)


# 3. Mixing positional and keyword arguments
# Valid: positional arguments come before keyword arguments.
calculate_bill("Laptop", price=50000, quantity=2)

# Invalid example (kept as a comment because it would stop this file running):
# calculate_bill(item="Laptop", 50000, 2)
# Positional arguments cannot follow keyword arguments in a function call.


# 4. Positional mapping can produce surprising results.
# Here, item=2, price="Laptop", and quantity=50000.
# "Laptop" * 50000 is valid Python string repetition.
calculate_bill(2, "Laptop", 50000)
