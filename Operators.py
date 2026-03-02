##OPERATORS
x = 10
y = 3

### Arithmetic operators
print("x + y =", x + y)      # sum of x and y
print("x - y =", x - y)      # difference of x and y
print("x * y =", x * y)      # product of x and y
print("x / y =", x / y)      # quotient of x and y
print("x // y =", x // y)    # floored quotient of x and y
print("x % y =", x % y)      # remainder of x / y
print("-x =", -x)            # x negated
print("+x =", +x)            # x unchanged
print("abs(x) =", abs(x))    # absolute value of x
print("int(4.7) =", int(4.7))   # converted to integer
print("float(5) =", float(5))   # converted to floating point
print("x ** y =", x ** y)    # x to the power y

####Truth value --> Any object is true unless,
####False values are --> None, False, 0, 0.0, empty sequences or collections: ‘’, [], ()

###Boolean operators /Logical operators
x = True
y = False

#### OR
print("x or y =", x or y)
    # If x is False → returns y, otherwise returns x

#### AND
print("x and y =", x and y)
    # If x is False → returns x, otherwise returns y

#### NOT
print("not x =", not x)
    # If x is False → True, else False

### Comparison operators
a = 10
b = 5
print("a < b  =", a < b)    # strictly less than
print("a <= b =", a <= b)   # less than or equal
print("a > b  =", a > b)    # strictly greater than
print("a >= b =", a >= b)   # greater than or equal
print("a == b =", a == b)   # equal
print("a != b =", a != b)   # not equal

### Identity operators
c = [1, 2, 3]
d = c
e = [1, 2, 3]
print("c is d     =", c is d)      # True (same object)
print("c is e     =", c is e)      # False (different objects)
print("c is not e =", c is not e)  # True (not the same object)

### Bitwise operators (work with integers)
x = 10   # 1010 in binary
y = 6    # 0110 in binary

#### Bitwise OR
print("x | y =", x | y)     # bitwise OR

####Bitwise XOR (exclusive OR)
print("x ^ y =", x ^ y)     # bitwise XOR

#### Bitwise AND
print("x & y =", x & y)     # bitwise AND

#### Left shift
print("x << 1 =", x << 1)   # shift left by 1 bit

#### Right shift
print("x >> 1 =", x >> 1)   # shift right by 1 bit

####Bitwise NOT (invert bits)
print("~x =", ~x)           # invert bits

#### Optional: show binary representation for clarity
print("\nBinary representations:")
print("x =", bin(x))
print("y =", bin(y))
print("x | y =", bin(x | y))
print("x ^ y =", bin(x ^ y))
print("x & y =", bin(x & y))

###Assigment operators
#### =  → assigns a value to a variable
x = 5
print("x =", x)

#### +=  → adds right value to variable and assigns result
x = 5
x += 5   # adds 5 to x
print("x += 5 →", x)

#### -=  → subtracts right value from variable and assigns result
x = 5
x -= 5   # subtracts 5 from x
print("x -= 5 →", x)

#### *=  → multiplies variable by right value and assigns result
x = 5
x *= 5   # multiplies x by 5
print("x *= 5 →", x)

#### /=  → divides variable by right value and assigns result (returns float)
x = 5
x /= 5   # divides x by 5
print("x /= 5 →", x)

#### %=  → assigns remainder after division
x = 5
x %= 5   # remainder of x divided by 5
print("x %= 5 →", x)

#### //=  → floor divides and assigns result
x = 5
x //= 5  # floor division of x by 5
print("x //= 5 →", x)

#### **=  → raises variable to power of right value and assigns result
x = 5
x **= 2  # x to the power of 2
print("x **= 2 →", x)

#### &=  → bitwise AND and assign result
x = 5
x &= 3   # bitwise AND between x and 3
print("x &= 3 →", x)

#### |=  → bitwise OR and assign result
x = 5
x |= 3   # bitwise OR between x and 3
print("x |= 3 →", x)

#### ^=  → bitwise XOR and assign result
x = 5
x ^= 3   # bitwise exclusive OR between x and 3
print("x ^= 3 →", x)

#### >>=  → shifts bits to the right and assigns result
x = 8
x >>= 1  # shift bits of x right by 1
print("x >>= 1 →", x)

#### <<=  → shifts bits to the left and assigns result
x = 8
x <<= 1  # shift bits of x left by 1
print("x <<= 1 →", x)

##SUMMARY
# -----------------------------
# Exponentiation
print("2 ** 3 =", 2 ** 3)  # raise to the power (2^3)


# -----------------------------
# Unary operators (complement, plus, minus)
x = 5
print("~x =", ~x)   # bitwise complement (invert bits)
print("+x =", +x)   # unary plus (keeps value the same)
print("-x =", -x)   # unary minus (negates value)


# -----------------------------
# Multiply, divide, modulo, floor division
a = 10
b = 3
print("a * b =", a * b)     # multiply
print("a / b =", a / b)     # divide (float result)
print("a % b =", a % b)     # modulo (remainder)
print("a // b =", a // b)   # floor division


# -----------------------------
# Addition and subtraction
print("a + b =", a + b)  # addition
print("a - b =", a - b)  # subtraction


# -----------------------------
# Bitwise shifts
print("a >> 1 =", a >> 1)  # right shift
print("a << 1 =", a << 1)  # left shift


# -----------------------------
# Bitwise AND
print("a & b =", a & b)  # bitwise AND


# -----------------------------
# Bitwise XOR and OR
print("a ^ b =", a ^ b)  # bitwise XOR
print("a | b =", a | b)  # bitwise OR


# -----------------------------
# Comparison operators
print("a < b  =", a < b)
print("a <= b =", a <= b)
print("a > b  =", a > b)
print("a >= b =", a >= b)


# -----------------------------
# Equality operators
print("a == b =", a == b)  # equal
print("a != b =", a != b)  # not equal


# -----------------------------
# Assignment operators
x = 5
x += 2   # add and assign
print("x after += 2 →", x)


# -----------------------------
# Identity operators
c = [1, 2]
d = c
print("c is d =", c is d)         # same object
print("c is not d =", c is not d)


# -----------------------------
# Membership operators
nums = [1, 2, 3]
print("2 in nums =", 2 in nums)
print("5 not in nums =", 5 not in nums)


# -----------------------------
# Logical operators
p = True
q = False
print("p and q =", p and q)
print("p or q =", p or q)
print("not p =", not p)