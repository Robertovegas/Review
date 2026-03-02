#List --> A sequence of values (can store ANY type).
##empty list
a = []
print(a)   # []

##list of integers
a = [1, 2, 3, 19]
print(a)

#mixed list
a = [-7.1, None, ["Bob","Jane","Mary",[[],[]]], True, 1000]
print(a)
print(len(a))   # number of elements

##INDEXING LISTS (STARTS AT 0)
print(a[2]) #['Bob', 'Jane', 'Mary', [[], []]]
###You can modify lists
a[2] = "Now I changed the list"
print(a)

##SLICING LISTS --> list[start:stop:step]
##REVERSE LISTS --> print(a[::-1])
#Skip elements / Move backwards / Combine slicing
print(a[1::2]) #this means: starting at 1, take every two elements
print(a[2::-2])
print(a[::-1][2::2])

#Concatenation & Repetition of lists
a1 = [1,2,3]
a2 = [4,5,6]
print(a1 + a2) #Concatenation
print(a2 * 3)  #Repetition
print(a1 + a2*3 + a1) #combined



