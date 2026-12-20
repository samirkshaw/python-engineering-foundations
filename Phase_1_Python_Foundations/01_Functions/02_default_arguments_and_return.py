"""
Topic: Default arguments and return values

Key ideas:
- A default value is used when the caller omits that argument.
- A supplied argument overrides its default.
- Required parameters must appear before default-valued parameters.
- return sends a value back to the caller; print only displays it.
"""


# 1. Default arguments
def student_details(name, course="CSE", college="AOT"):
    print(f"Name: {name}")
    print(f"Course: {course}")
    print(f"College: {college}")
    print("-" * 25)


student_details("Samir")
student_details("Samir", "ECE")
student_details("Samir", "CSE", "IIT")


# 2. Defaults can be overridden using positional or keyword arguments.
def order_details(item, quantity=1, delivery="Standard"):
    print(f"Item: {item}")
    print(f"Quantity: {quantity}")
    print(f"Delivery: {delivery}")
    print("-" * 25)


order_details("Laptop")
order_details("Mouse", 3)
order_details("Keyboard", delivery="Express")
order_details("Monitor", 2, "Express")


# 3. Required parameters must come before default parameters.
def calculate(price, quantity=1):
    return price * quantity


# Invalid definition (kept as a comment):
# def invalid_calculate(price=100, quantity):
#     return price * quantity
# A non-default parameter cannot follow a default parameter.


# 4. print() versus return
def add_print(a, b):
    print(a + b)


def add_return(a, b):
    return a + b


x = add_print(10, 20)  # Displays 30; x receives None.
y = add_return(10, 20)  # y receives 30.

print("x =", x)
print("y =", y)

# Returned values can be reused in later calculations.
result = add_return(10, 20)
final_result = result * 2
print("Final result:", final_result)


# 5. Default arguments combined with return
def calculate_total(price, quantity=2, discount=0):
    total = price * quantity
    total = total - discount
    return total


print(calculate_total(100))                 # 200
print(calculate_total(100, 5))              # 500
print(calculate_total(100, 5, 50))          # 450
print(calculate_total(100, discount=20))    # 180


# 6. A bare return, or reaching the end of a function,
# returns None.
def no_explicit_value():
    return


def no_return_statement():
    print("This function has no return statement.")


print(no_explicit_value())   # None
print(no_return_statement()) # Prints the message, then None
