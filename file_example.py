#A way to store data permanently on disk (hard drive, flash drive).
#opening a file --> open(filename, mode)
fd = open("text.txt", "r")

#METHOD 1
fd = open("text.txt", "r")
content = fd.read()
print(content)
fd.close()

#METHOD 2 (RECCOMENDED)
fd = open("text.txt", "r")

for line in fd:
    print(line.strip())

fd.close()

#METHOD 3 (SAFER)
with open("text.txt") as fd:
    for line in fd:
        print(line.strip())
#_______________________________
try:
    with open("text.txt") as fd:
        print("File opened successfully")
        content = fd.read()
        print(content)
    print("File closed successfully")

except FileNotFoundError:
    print("File not found")

