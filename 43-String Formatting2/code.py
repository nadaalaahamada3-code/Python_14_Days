name = "nada"
age = 20
country = "egypt"
# 1
print("my name is %s and my age is %d" % (name,age))
# 2
print("my name is {} and my age is {}".format(name,age))
# 3
print("my name is {} and my age is {:f}".format(name,age))
print("my name is {} and my age is {:.2f}".format(name,age))

print("the price is {}".format(1000000))
print("the price is {:,}".format(1000000))