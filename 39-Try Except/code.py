try:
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


