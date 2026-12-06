# البرمجة الكائنية — الجزء 6

## Video Number
#53

## What I Learned
-

## Important Notes
-

## Code Explanation
- class car:
    def __init__(self,color, price, model):
        self.myColor = color
        self.myPrice = price
        self.myModel = model

BMW = car("red", 80, 2018)
print(BMW.myColor)
print(BMW.myPrice)
print(BMW.myModel)


class car:
    def __init__(self,color, price, model):
        self.myColor = color
        self.myPrice = price
        self.myModel = model
    def myCar(self):
        if self.myModel >= 2018:
            self.myPrice += 50
            print(f" new model {self.myPrice}")
        else:
            self.myPrice -= 20
            print(f" new model {self.myPrice}")


BMW = car("red", 80, 2018)
ford = car("white", 70, 2010)
BMW.myCar()
ford.myCar()

## Challenges I Solved
-

## Questions I Still Have
-
