

# Comments
# Single-line comment
# This is a comment in Python
# Multi-line comment - Python does not really have a syntax for multiline comments.
# Consecutive `#` Symbols can be used for multi-line comments as well
# You can use triple quotes for multi-line comments as shown below:



"""
This is a comment
written in
more than just one line
"""
print("Hello, World!")


query = """
SELECT id, name
FROM users
WHERE active = 1;
"""

print(query)

msg = """He said, "It's working!" """
print(msg)


def add(a, b):
    """Return the sum of two integers."""
    return a + b

print(add(6,8))
print(add.__doc__)


