# from rational import Rational
class Rational:
    def __init__(self,numerator,denominator):
        self.numerator=numerator
        self.denominator=denominator
    def __add__(self,other):
        
        numerator=self.numerator * other.denominator + other.numerator * self.denominator
        denominator=self.denominator * other.denominator
        return Rational(numerator,denominator)
    def __str__(self):
        return f"{self.numerator}/{self.denominator}"
    
r1=Rational(3,4)        
r2=Rational(5,6)
print(f"R1:{r1}")        
print(f"R2:{r2}")
print(f"R1+R2:{r1+r2}")        