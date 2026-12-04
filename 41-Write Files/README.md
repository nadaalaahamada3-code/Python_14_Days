# الكتابة في الملفات (Write Files)

## Video Number
#41

## What I Learned
- كتابة وتعديل نصوص الملف الخارجي

## Important Notes
- بتنزل ما يكتب بعدها في سطر جديد (\n) 

- عند ادخال ملف غير موجود يقوموا بإنشاء الملف المدخل بنفس الاسم (w,w+,a,a+)


## Code Explanation
- files = open("40-Read Files/test.txt", "r+")
print(files.write("ali"))
files.close()

files = open("40-Read Files/test.txt", "a")
print(files.write("\namal"))
files.close()

files = open("40-Read Files/test.txt", "a+")
print(files.write("\ntasnim"))
files.close()

## Challenges I Solved
- لا يوجد

## Questions I Still Have
- لا يوجد