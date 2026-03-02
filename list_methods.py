#append() --> Adds ONE element to the end.
a = [1,2,3]
a.append(27)
print(a)

#extend () --> Adds another list (element by element).
b = ["Bob"] * 4
a.extend(b)
print(a)

#pop() --> Removes by index and returns the removed element.
x = a.pop(3) #removed 27
print(x)
print(a)

#remove () --> Removes by value.
a.remove("Bob")  #Removes all "Bob" safely.


#IMPORTANT CONCEPTS
##Lists are mutable/editable (unlike strings)
lst = [1,3,5]
lst[1] = 10
print(lst)

#Nested Lists --> lists can contain other lists
a = [1, [2,3], 4]
print(a[1][0])   # 2

#in operator
print(1 in a)
print("Bob" in a)

#len(list) --> lenght of the list



