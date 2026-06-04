# Compare in binary number is called bitwise operators
# These Operators are used to compare the binary numbers
""" Types
1 AND (&) Operator :- both values are one = 1 otherwise zero
for example  of AND operators
           operation           result
           0 & 0                0
           1 & 0                0
           0 & 1                0
           1 & 1                1 """
print(bin(16))

a = 10
b = 8
print(a & b)

""" 2 OR (|) Operator :- both values are zero = 0 otherwise 1
for example  of OR operators
           operation           result
           0 | 0                0
           1 | 0                1
           0 | 1                1
           1 | 1                1 """
a = 10
b = 8
print(a | b)

""" 3 XOR (^) Operator   :- both values are same = 0 otherwise 1
for example  of XOR operators
           operation           result
           0 ^ 0                0
           1 ^ 0                1
           0 ^ 1                1
           1 ^ 1                0 """
a = 10
b = 8
print(a ^ b)


#4 << zero fill left shift
print(10>>1)
print(10>>3)
print(10>>6)

# 5 >> zero fill right shift
print(10<<1)
print(10<<3)
print(10<<6)