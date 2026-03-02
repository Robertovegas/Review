#While statement
#You MUST:
    ##Initialize counter before loop
    ##Update counter inside loop
#Counter
n = 1
result = 0

#while condition:
while n < 10:
    result += n
    n += 1

print("The sum is", result)

#Infinite while
##while True:
while True:
    num = input("Give me a number (type quit to exit): ")
    num2 = input("Give me another number (type quit to exit): ")

    if num == "quit" or num2 == "quit":
        break #Exit infinite loops

    num = int(num)
    num2 = int(num2)

    if num2 == 0:
        print("Cannot divide by zero")
        continue #Skips the rest of current iteration. Goes back to checking the condition

    print("Result:", num / num2)