#They are the recommended and most readable way to insert variables into strings.
#Basic syntax
## f"some text {expression}"

name = "Eric"
age = 74

print(f"Hello, {name}. You are {age}.")

#Expressions Inside
print(f"The sum of 1 + 2 is {1 + 2}")

#Calling Functions Inside
def to_lowercase(text):
    return text.lower()
name = "Bogdan Ratiu"
print(f"{to_lowercase(name)} thinks he is funny.")

name = "ERIC"
print(f"Lowercase: {name.lower()}")

#Formatting Numbers (Very Important)
price = 12.5
print(f"Price: {price:.2f}") #.2f → 2 decimal places