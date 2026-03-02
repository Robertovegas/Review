#A method is a function that belongs to an object.
#object.upper() --> writes in capital letter
#object.lower()-- writes in lowercase
##object.method
hi = "HELLO"
print(hi.lower())   # hello

#dir() fucntion --> Lists all available methods and attributes of an object.
hi = "Hello"
print(dir(hi))

#help()function --> Shows documentation for a method or object.
hi = "Hello"
help(hi.lower)

#| Method           | What It Does            |
#| ---------------- | ----------------------- |
#| `.lower()`       | Converts to lowercase   |
#| `.upper()`       | Converts to uppercase   |
#| `.strip()`       | Removes spaces at edges |
#| `.replace(a, b)` | Replaces text           |
#| `.split()`       | Splits into list        |
#| `.find()`        | Finds position          |
#| `.count()`       | Counts occurrences      |
#| `.startswith()`  | Checks prefix           |
#| `.endswith()`    | Checks suffix           |

#Parsing Strings (Extracting Data)
##find() --> Finds the first occurrence of a substring inside a string.
text = "banana"
print(text.find("na"))   # 2
print(text.find("xyz"))  # -1 if not found

#Strings are immutable --> You CANNOT change a string after it is created.

##You must create a new string so you can change it
s = "Cat"
s2 = "R" + s[1:]
print(s2)   # Rat
