# It is possible to write programs that in case of exception do not stop,
# but rather do a certain action.

try: # code that might cause an error
    num = int(input("Give me a number: "))
    print("The square of the number read is:", num ** 2)

except :
    print("Please give me a proper number")
    # code that runs if that error happens
    # Except ValueError → catches wrong type input (e.g., letters instead of numbers)
    # ZeroDivisionError → catches division by zero
else: #only is no exception is runned
    print("The  number is", num)
    # runs if no exception occurred
finally:
    print("This always runs")
