egyptian = True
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
