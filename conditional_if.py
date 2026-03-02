#IF Statement
number = 6

if number % 2 == 0:
    print("Even number")

#IF&ELSE --> When there are exactly two possible outcomes
if number % 2 == 0:
    print("Even")
else:
    print("Odd")

#IF&ELSE&ELIF
##You can have unlimited elif
a=13
b=15
if a > b:
    print("a is greater")
elif a < b:
    print("a is smaller")
else:
    print("a equals b")

#NESTED IF --> When decisions depend on previous conditions
if a == b:
    print("Equal")
else:
    if a < b:
        print("a is smaller")
    else:
        print("a is greater")

#EXAMPLE
age = int(input("Enter your age: "))
has_id_input = input("Do you have an ID? (yes/no): ").lower()

has_id = has_id_input.lower() == "yes" #.lower() --> string method that converts all letters in a string to lowercase.

if age >= 18 and has_id:
    print("Allowed to enter")
else:
    print("Access denied")