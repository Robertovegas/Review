#def -->  creates (defines) a reusable block of code.
def name(parameters):
    """Optional docstring describing purpose, params, return."""
    # body
    return value  # optional

def greeting():
    """
    Prints out a bunch of greeting in various languages
    :return: None
    """
    print("Hello")
    print("Hola")
    print("Bonjour")
    print("Privet")
    print("Ciao")
    print("Hallo")
    print("Ni hao")

def add_numbers(a, b, c=0):
    """
       Adds 2 or 3 numbers
       :param a: first number
       :param b: second number
       :param c: third number
       :return: result of the addition of 3 numbers
       """
    return a + b + c
print(add_numbers(1,2,3))
print(add_numbers(5,7))