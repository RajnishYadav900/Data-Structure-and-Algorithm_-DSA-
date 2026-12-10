class Complex:
    def __init__(self, real, img):
        self.real = real
        self.img = img

    def add(self, other):
        real_part = self.real + other.real
        img_part = self.img + other.img
        return Complex(real_part, img_part)

    def display(self):
        print(f"{self.real} + {self.img}i")


# Input from user
r1 = int(input("Enter real part of first complex number: "))
i1 = int(input("Enter imaginary part of first complex number: "))

r2 = int(input("Enter real part of second complex number: "))
i2 = int(input("Enter imaginary part of second complex number: "))

# Object creation
c1 = Complex(r1, i1)
c2 = Complex(r2, i2)


 
# Addition
result = c1.add(c2)

# Output
print("Sum of complex numbers:")
result.display()