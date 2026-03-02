#FOR --> Known number of iterations

#for variable in iterable:
    # block of code

result = 0
for i in range(0, 10):
    result += i

print("Sum:", result)

for i in range(10):
    if i == 5:
        break
    print(i)

##Range () --> range(start, stop, step)
range(10)        # 0 to 9
range(1, 11)     # 1 to 10
range(0, 30, 5)  # 0, 5, 10, 15, 20, 25
range(10, 0, -1) # 10 down to 1
range(0)         # empty
range(1, 0)      # empty
