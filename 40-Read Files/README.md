# قراءة الملفات (Read Files)

## Video Number
#40

## What I Learned
- قراءة ملف خارجي بعدة طرق

## Important Notes
- r    Read
- w    write
- a    append
- r+   Read+Write
- : للتأكد من الملف قابل للقراءه نستخدم 
print(اسم المتغير.readable())

- : لقراءة الملف سطر سطر نستخدم 
print(اسم المتغير.readline())
ولطباعة السطر الذي يليه نكرر نفس الامر

- : لقراءة الملف في قائمه نستخدم 
print(اسم المتغير.readlines())

- : لقراءة الملف كما هو  نستخدم 
print(اسم المتغير.read())


## Code Explanation
- files = open("40-Read Files/test.txt", "r")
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

## Challenges I Solved
- اللي عملته text لم يتم التعرف على ملف 

## Questions I Still Have
- 
