# دوال المجموعات (Set Methods)

## Video Number
#26

## What I Learned
- union
_ add
_ remove
_ discard
_ clear

## Important Notes
-: 2 Set لدمج  
 print(اسم اول متغير.union(اسم ثاني متغير))
               أو
print( اسم ثاني متغير | اسم اول متغير)

_: Set لاضافة عنصر واحد داخل
اسم المتغير.add(العنصر المراد اضافته)

_: Set لاضافة اكثر من عنصر داخل
اسم المتغير.add(العنصر الاول المراد اضافته)
اسم المتغير.add(العنصر الثاني المراد اضافته)
وهكذا

_: Set لحذف عنصر واحد داخل
اسم المتغير.remove(العنصر المراد حذفه)

-error يعطي remove عند كتابة عنصر غير موجود داخل 

_: Set لحذف عنصر واحد داخل
اسم المتغير.discard(العنصر المراد حذفه)

-error لا يعطي discard عند كتابة عنصر غير موجود داخل 

_: Set لحذف جميع العناصر داخل
اسم المتغير.clear()


## Code Explanation
-a = {1,2,3}
b = {4,5,6}
print(a.union(b))
print(a|b)

a = {1,2,3}
a.add(4)
a.add(5)
print(a)

a = {1,2,3}
a.add(4)
a.add(5)
print(a)

a = {1,2,3}
a.remove(2)
print(a)

a = {1,2,3}
a.discard(6)
print(a)

a = {1,2,3}
a.clear()
print(a)


## Challenges I Solved
- لا يوجد

## Questions I Still Have
- لا يوجد
