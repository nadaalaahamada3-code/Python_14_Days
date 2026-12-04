files = open("40-Read Files/test.txt", "r")
print(files.readable())
files.close()

files = open("40-Read Files/test.txt", "w")
print(files.readable())
files.close()

files = open("40-Read Files/test.txt", "r")
print(files.readlines())
files.close()

files = open("40-Read Files/test.txt", "r")
print(files.readline())
print(files.readline())
print(files.readline())
print(files.readline())
files.close()

files = open("40-Read Files/test.txt", "r")
print(files.read())
files.close()