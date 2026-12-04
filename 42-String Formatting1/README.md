# تنسيق النصوص — الجزء 1

## Video Number
#42

## What I Learned
- %s %d %f
للربط بين النصوص والارقام

## Important Notes
- ترمز للنص (%s)
- ترمز للارقام الصحيحه (%d)
- ترمز للارقام العشرية (%f)

## Code Explanation
- name = "nada"
age = 20
country = "egypt"
# print("my name is "+name+" my age is "+str(age)+" my nationality is "+country)

print("my name is %s my age is %s my nationality is %s " % (name, age, country))
print("my name is %s" % name)

# %s %d %f

print("my age is %.3f" % age)
print("my age is %f" % age)

## Challenges I Solved
- لا يوجد

## Questions I Still Have
- لا يوجد
