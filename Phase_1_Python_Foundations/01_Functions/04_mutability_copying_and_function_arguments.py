"""
Topic: Mutability, object references, copying, and function arguments

Key ideas:
- Names refer to objects.
- Mutable objects can be changed in place.
- Rebinding a name is different from mutating an object.
- A shallow copy shares nested objects; a deep copy recursively copies them.
- Python passes object references by assignment (call by sharing).
"""

import copy


# 1. Aliasing: two names refer to the same list object.
numbers = [10, 20, 30]
alias = numbers

alias.append(40)

print("Aliasing:")
print("numbers:", numbers)
print("alias:", alias)
print("Same object:", numbers is alias)


# 2. Rebinding a name does not mutate the object it previously referred to.
first = [1, 2, 3]
second = first

second = [7, 8, 9]

print("\nRebinding:")
print("first:", first)
print("second:", second)
print("Same object:", first is second)


# 3. Equality compares values; identity compares object identity.
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print("\nEquality vs identity:")
print("a == b:", a == b)
print("a is b:", a is b)
print("a is c:", a is c)


# 4. Shallow copy: a new outer list, but nested lists are shared.
original = [[1, 2], [3, 4]]
shallow = original.copy()

shallow[0].append(99)  # Mutates a nested list shared with original.
shallow.append([5, 6])  # Changes only shallow's outer list.

print("\nShallow copy:")
print("original:", original)
print("shallow:", shallow)


# 5. Replacing an outer-list element is different from mutating a shared child.
original = [[1, 2], [3, 4]]
shallow = original.copy()

shallow[0] = [99, 100]  # Replaces an element only in shallow.
shallow[1].append(50)   # Mutates a nested list shared with original.

print("\nShallow copy: replacement vs nested mutation:")
print("original:", original)
print("shallow:", shallow)


# 6. Deep copy: nested mutable objects are copied recursively.
original = [[1, 2], [3, 4]]
deep = copy.deepcopy(original)

deep[0].append(10)
deep[1].append(20)

print("\nDeep copy:")
print("original:", original)
print("deep:", deep)


# 7. Function argument: mutating the shared list is visible to the caller.
def append_item(items):
    items.append(100)


values = [1, 2, 3]
append_item(values)

print("\nFunction mutation:")
print("values:", values)


# 8. Reassigning a local parameter does not reassign the caller's name.
def reassign_parameter(items):
    items = [100, 200]
    items.append(300)


values = [1, 2, 3]
reassign_parameter(values)

print("\nFunction parameter reassignment:")
print("values:", values)


# 9. Mutation followed by reassignment: only the mutation affects the caller.
def update_list(items):
    items[0] = 500
    items = [10, 20, 30]


values = [1, 2, 3]
update_list(values)

print("\nMutation followed by local reassignment:")
print("values:", values)


# 10. Immutable objects cannot be changed in place; rebinding creates a new binding.
count = 10
another_count = count
another_count = 20

print("\nImmutable integer and rebinding:")
print("count:", count)
print("another_count:", another_count)
