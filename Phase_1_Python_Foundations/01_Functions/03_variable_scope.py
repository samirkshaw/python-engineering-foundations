"""
Topic: Variable scope and the LEGB rule

LEGB lookup order:
L - Local: inside the current function
E - Enclosing: inside an outer function
G - Global: module-level scope
B - Built-in: names such as print(), len(), and range()
"""


# 1. Local and global variables with the same name
x = 10


def local_example():
    x = 20
    print("Local x:", x)


local_example()
print("Global x:", x)


# 2. A function can read a global variable if no local one exists.
value = 100


def read_global():
    print("Global value:", value)


read_global()


# 3. Enclosing scope: inner() finds x in outer().
def outer():
    x = 50

    def inner():
        print("Enclosing x:", x)

    inner()


outer()


# 4. A local variable in inner() does not change outer()'s variable.
def outer_with_local_inner():
    x = 50

    def inner():
        x = 25
        print("Inner local x:", x)

    inner()
    print("Outer x:", x)


outer_with_local_inner()


# 5. global modifies the module-level variable.
global_value = 10


def modify_global():
    global global_value
    global_value = 30


modify_global()
print("Modified global value:", global_value)


# 6. nonlocal modifies a variable in the nearest enclosing function.
def outer_with_nonlocal():
    x = 50

    def inner():
        nonlocal x
        x = 25

    inner()
    print("Outer x after nonlocal:", x)


outer_with_nonlocal()


# 7. global inside a nested function still refers to module scope.
x = 10


def outer_global_example():
    x = 20

    def inner():
        global x
        x = 30

    inner()
    print("Outer:", x)


outer_global_example()
print("Global:", x)
