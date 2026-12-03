# معالجة الأخطاء try / except

## Video Number
#39

## What I Learned
- طريقة ابلاغ المستخدم بالخطأ عند ادخال نص بدلا من ارقام
- طريقة معرفة نوع الخطأ

## Important Notes
-

## Code Explanation
- try:
    num = int(input("enter number: "))
    print(num)
except:
    print("invalid value")


try:

    x = 1/0
    num = int(input("enter number: "))
    print(num)
except ZeroDivisionError:
    print("division error")
except:
    print("invalid value")


try:
    
    x = 1/0
    num = int(input("enter number: "))
    print(num)
except ZeroDivisionError as error:
    print("error")
except ValueError as error :
    print("invalid value")

## Challenges I Solved
- لا يوجد

## Questions I Still Have
- لا يوجد
