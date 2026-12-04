files = open("40-Read Files/test.txt", "r+")
print(files.write("ali"))
files.close()

files = open("40-Read Files/test.txt", "a")
print(files.write("\namal"))
files.close()

files = open("40-Read Files/test.txt", "a+")
print(files.write("\ntasnim"))
files.close()