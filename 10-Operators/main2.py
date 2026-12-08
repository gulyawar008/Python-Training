#Membership Operators - Used to test if a sequence contains a certain element - in and not in


fruits = ["apple", "banana", "cherry"]

print("banana" in fruits)



fruits = ["apple", "banana", "cherry"]

print("pineapple" not in fruits)


# Membership in Strings
# The membership operators also work with strings:

text = "Hello World"

print("H" in text)
print("hello" in text)
print("z" not in text)

#**Bitwise Operators

print(6 & 3)
#The binary representation of 6 is 0110
#The binary representation of 3 is 0011


print(6 | 3)
#The binary representation of 6 is 0110
#The binary representation of 3 is 0011


print(6 ^ 3)
#The binary representation of 6 is 0110
#The binary representation of 3 is 0011


print(~6)
#The binary representation of 6 is 0110
#The ~ operator inverts the bits and returns 1001, which is -7 in decimal (two's complement representation).

#Example
#The << operator is a left shift operator that shifts the bits of its operand to the left by the specified number of positions:

print(6 << 1)
#The binary representation of 6 is 0110
#The << operator shifts the bits to the left by 1 position and returns 1100, which is 12 in decimal.

#Example
#The >> operator is a right shift operator that shifts the bits of its operand to the right by the specified number of positions:

print(6 >> 1)
#The binary representation of 6 is 0110
#The >> operator shifts the bits to the right by 1 position and returns 0011, which is 3 in decimal.

#Example
#The & operator can also be used with more than two operands. It performs a bitwise AND operation on all the operands:

print(6 & 3 & 2)
#The binary representation of 6 is 0110
#The binary representation of 3 is 0011
#The binary representation of 2 is 0010
#Then the & operator compares the bits and returns 0010, which is 2 in decimal.

#Example
#The | operator can also be used with more than two operands. It performs a bitwise OR operation on all the operands:

print(6 | 3 | 2)
#The binary representation of 6 is 0110
#The binary representation of 3 is 0011
#The binary representation of 2 is 0010

#Example
#The ^ operator can also be used with more than two operands. It performs a bitwise XOR operation on all the operands:

print(6 ^ 3 ^ 2)   # Because XOR is associative and commutative, grouping it in any order gives the same result
#The binary representation of 6 is 0110
#The binary representation of 3 is 0011
#The binary representation of 2 is 0010

#Example
#The ~ operator can also be used with more than one operand, but it is applied individually to each operand:

print(~6, ~3)
#The binary representation of 6 is 0110
#The binary representation of 3 is 0011
#The ~ operator inverts the bits of 6 and returns 1001, which is -7 in decimal (two's complement representation).
#The ~ operator inverts the bits of 3 and returns 1100, which is -4 in decimal (two's complement representation).

#Example
#The << operator can also be used with more than one operand, but it is applied individually to each operand:

print(6 << 1, 3 << 2)
#The binary representation of 6 is 0110
#The binary representation of 3 is 0011
#The << operator shifts the bits of 6 to the left by 1 position and returns 1100, which is 12 in decimal.
#The << operator shifts the bits of 3 to the left by 2 positions and returns 1100, which is 12 in decimal.
