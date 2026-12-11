#Operator Precedence Example

'''
()	                      Parentheses
**	                      Exponentiation
+x  -x  ~x	              Unary plus, unary minus, and bitwise NOT
*  /  //  %	               Multiplication, division, floor division, and modulus
+  -	                  Addition and subtraction
<<  >>	                  Bitwise left and right shifts
&	                      Bitwise AND
^	                      Bitwise XOR
|	                      Bitwise OR
==  !=  >  >=  < <=
is  is not  in  not in 	  Comparisons, identity, and membership operators
not	                      Logical NOT
and	                      AND
or	                      OR

'''


print((6 + 3) - (6 + 3))

print('Exponentiation and Unary Operators')
print(100 - 3 ** 3)
print(100 + ~3)

print('Multiplication, Division, Floor Division, and Modulus Operators')
print(100 + 5 * 3)
print(100 / 5 * 3)
print(100 // 5 * 3)
print(100 % 5 * 3)


print('Bitwise Shift Operators')
print(8 >> 4 - 2)


print('Bitwise AND, XOR, OR Operators')
print(6 & 2 + 1)
print(6 ^ 2 + 1)
print(6 | 2 + 1)


print('Comparison Operators')
print(6 == 2 + 1)
print(6 != 2 + 1)
print(6 > 2 + 1)
print(6 >= 2 + 1)
print(6 < 2 + 1)
print(6 <= 2 + 1)


print('Identity and Membership Operators')
print(6 is 2 + 1)
print(6 is not 2 + 1)
print(2 + 1 in [1, 2, 3])
print(2 + 1 not in [1, 2, 3])
print(not (2 + 1 in [1, 2, 3]))
print(not (2 + 1 not in [1, 2, 3]))

print('Logical Operators')
print(not True)
print(True and False)
print(True or False)


admins= {"alice", "bob", "charlie"}
editors = {"lisa", "john", "bob"}

powers = {"edit", "sign"}

admins.add("john")  

print("alice" in admins)
print(admins | editors)
print(admins & editors)     
print(admins - editors)    
print(admins ^ editors) 



