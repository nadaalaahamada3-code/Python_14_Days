# الجملة الشرطية if

## Video Number
#30

## What I Learned
- if كتابة معادلة 

## Important Notes
- == بمعنى هل

- : لو الشرط صح 
if egyptian:
    أو
if egyptian == True:

- : لو الشرط خطأ
if not egyptian:
       أو
if egyptian == false

- في حالة عدم تحقق الشرط الأول else نستخدم

- : لتحقيق شرطين في نفس الوقت
if المتغير الاول and المتغير الثاني

- : لتحقيق شرط واحد من الشرطين
if المتغير الاول or المتغير الثاني

- : لادخال شرط ثاني عند حدوث خلل في كتابه احد المتغيرين 
if المتغير الاول and المتغير الثاني
elif المتغير الاول and المتغير الثاني

- != بمعنى لا يساوي


## Code Explanation
-egyptian = True
if egyptian == True:
    print("I am Egyption")

egyptian = True
if egyptian:
    print("I am Egyption")

egyptian = False
if not egyptian:
    print("I am Egyption")

    egyptian = True
if egyptian:
    print("I am Egyption")
else:
    print ("I am Not Egyptian")

egyptian = False
if egyptian:
    print("I am Egyption")
else:
    print ("I am Not Egyptian")


email = "x@gmail.com"
password = 1234
if email == "x@gmail.com" and password == 1234:
    print("welcome")
elif email == "x@gmail.com" and password != 1234:
    print("invalid password")
elif email != "x@gmail.com" and password == 1234:
    print("invalid email")
else:
    print("invalid email and password")


## Challenges I Solved
- لا يوجد

## Questions I Still Have
- لا يوجد
