#Strings --> A string is a collection of characters (any characters)
##INDEXING
hi = "Hello"
print(hi[0]) #First value

##The + operator joins (concatenates) two strings.
bye = "Bye"
print(hi + bye)        # HelloBye
print(hi + " " + bye)  # Hello Bye

###You cannot add string + number , it should be:
print("Age: " + str(20))

##The * operator repeats the string n times.
print(3 * "abc")   # abcabcabc
print(hi * 4)      # HelloHelloHelloHello

##len() function --> Returns the number of characters in a string. (Spaces and punctuation count as characters)
x = "Hello!"
print(len(x))   # 6
print(hi[len(hi) - 1] )  # Last character

##A string can be looped through using for.
hi = "Hello"
for letter in hi:
    print(letter)

for i in range(len(hi)):
    print(i, hi[i])

##Strings can be compared using: ==   !=   <   >   <=   >=
y = "banana"
###Equality
print(y == "banana")   # True
print(y == "Banana")   # False

###Alphabetical comparison: Uppercase letters < lowercase letters
print("apple" < "banana")   # True
print("banana" > "bana")    # True
print("banana" < "Banana")  # False

###In operator --> Checks if one string exists inside another.
print("ba" in y)   # True
print("baN" in y)  # False (case matters)

###String slicing --> string[start:stop:step]
s = "Hello world!"
s[1:3]     # 'el'
s[:4]      # 'Hell'
s[4:]      # 'o world!'
s[::3]     # 'Hlwl' --> (Takes every 3rd character)
s[::-1]    # '!dlrow olleH' #Reverse string
s[-1]   # last character
s[-3:]  # last 3 characters

###SUMMARY String comparison / slicing
#| Feature        | Use For            |
#| `==`           | Exact comparison   |
#| `< >`          | Alphabetical order |
#| `in`           | Substring search   |
#| `[start:stop]` | Extract part       |
#| `[::step]`     | Pattern extraction |
#| `[::-1]`       | Reverse string     |

