#OPERATORS
''' operators are special symbols that carry out arithmetic or logical computation.
 The value that the operator operates on is called the operand.
   For example: in 2 + 3, + is the operator and 2 and 3 are the operands.
    the operators of python can be classified into the following categories:
    1. Arithmetic operators
    2. Comparison operators
    3. Assignment operators
    4. Logical operators'''

a = 10
b = 20
print("Arithmetic Operators:")
print("Addition:", a + b)  # Addition 
print("Subtraction:", a - b)  # Subtraction
print("Multiplication:", a * b)  # Multiplication
print("Division:", a / b)  # Division
print("Modulus:", a % b)  # Modulus
print("Exponentiation:", a ** b)  # Exponentiation
print("Floor Division:", a // b)  # Floor Division

#area of circle
radius=15
area_of_circle=3.14*radius**2
print("area_of_circle= ",radius)

#area of rectangle
length = 10
width = 20
area_of_rectangle = length*width
print('area_of_rectangle: ',area_of_rectangle)

#weight of an object
mass = 90
gravity = 9.81
weight= mass * gravity
print('weight: ',weight,'N')

#density of a liquid
mass = 89
volume = 0.075
density = mass / volume
print('density: ',density,'kg/m^3')

#COMPARISION    
print('Comparision operator')
print(3==2)
print(3>2)
print(2<3)
print(3>=2)
print(2<=2)
print(3!=2)
print(len("Moulali")>len("Shaik"))
print(len('milk')==len('meat'))
print(len('shaik')!=len('Moulali'))
print(len('shaik')<len('moulali'))
print('True == Tree:',True == True)
print('True == False:', True == False)
print('False == False:', False == False)

# (is, is not, in, not in)
print('o in Moulali:', 'o' in "moulali")
print('o not in Moulali:', 'o' not in "moulali")
print('M is M:', 'M' is 'M')
print('M is not M:', 'M' is not 'M')
print('8 is 2**3:', 8 is 2**3)

print("LOGICAL OPERATORS")
print(3>2 and 4>3)
print(3>2 and 4<3)
print(3>2 or 4>2)
print(3>2 or 4<3)
print(3<2 or 4<3)
print(not 3>2)

#EXERCISES
print('EXERCISES USING OPERATORS')
# 1.Declare your age as integer variable
age =int(20)
# 2. Declare your height as a float variable
Height = float(5.5),'ft'
# 3. Declare a variable that store a complex number
complex = 2+3j

# 4. Write a script that prompts the user to enter base and height of the triangle and calculate an area of this triangle (area = 0.5 x b x h)
Base= int(input('Enter Base: '))
Height= int(input('Height: '))
area = 0.5*Base*Height
print('The area of the Triangle:',area)

# 5. Write a script that prompts the user to enter side a, side b, and side c of the triangle. Calculate the perimeter of the triangle (perimeter = a + b + c).
a=int(input('Enter side a:'))
b=int(input('Enter side b:'))
c=int(input('Enter side c:'))
perimeter=a*b*c
print('The perimeter of the triangle is:',perimeter)

# 6. Get length and width of a rectangle using prompt. Calculate its area (area = length x width) and perimeter (perimeter = 2 x (length + width))
length= int(input('Enter length: '))
width= int(input('width: '))
area  = length*width
perimeter = 2*(length+width)
print('The perimeter of the area is:',area)
print('The perimeter of the rectangle is:',perimeter)

# 7. Get radius of a circle using prompt. Calculate the area (area = pi x r x r) and circumference (c = 2 x pi x r) where pi = 3.14.
radius=int(input('Enter radius value: '))
area_of_circle=3.14*radius**2
circumference=2*3.14*radius
print("area_of_circle= ",radius)
print('circumference: ',circumference)

# 8. Calculate the slope, x-intercept and y-intercept of y = 2x -2

# Equation: y = 2x - 2 where y=mx+b (m is slope and b is y intercept)
slope8= 2
y_intercept = -2

#To find the x-intercept, set y = 0 and solve:
# 0 = 2x - 2, so x = 1
x_intercept = 1

print("Slope8:", slope8)
print("x-intercept:", (x_intercept, 0))
print("y-intercept:", (0, y_intercept))

# 9. Slope is (m = y2-y1/x2-x1). Find the slope and Euclidean distance between point (2, 2) and point (6,10)

import math
x1,y1=2,2
x2,y2=6,10
slope9=y2-y1/x2-x1
euclidean=math.sqrt((x2-x1)**2  + (y2-y1)**2)
print('slope9: ',slope9)
print('euclidean: ',euclidean)

# 10. compare slopes in task 8 and 9
print(slope8 > slope9)
print(slope8 <slope9)
print(slope8==slope9)
print(slope8!=slope9)

# 11. Calculate the value of y (y = x^2 + 6x + 9). Try to use different x values and figure out at what x value y is going to be 0.
x=int(input('enter x value:' ))
y=x**2+6*x+ 9
print('y:',y)

# 12. Find the length of 'python' and 'dragon' and make a falsy comparison statement.

print('python length:',len('python'))
print('dragon length:',len('dragon'))
print('python>dragon:',len('python') > len('dragon'))

# 13. Use and operator to check if 'on' is found in both 'python' and 'dragon'
print('on in dragon & python:',('on' in 'python') and ('on' in 'dragon'))

# 14 I hope this course is not full of jargon. Use in operator to check if jargon is in the sentence.
print('jargon:','jargon' in 'I hope this course is not full of jargon')

# 15. There is no 'on' in both dragon and python
print('no_on_in_python_dragon:',('on' not in 'python') and ('on' not in 'dragon'))

# 16. Find the length of the text python and convert the value to float and convert it to string
python_length=len('python')
print(float(python_length))
print(str(python_length))

# 17. Even numbers are divisible by 2 and the remainder is zero. How do you check if a number is even or not using python?
number=int(input('enter the value:'))
print('divisible by 2:',number%2==0)

float_value=2.7
print('float_value:',float_value)
print('floor_value:',7//3)
print('floor_division:',7//3 == int(float_value))

# 18. Check if type of '10' is equal to type of 10
print("'10' == 10:",type('10')==type(10))

# 19. Check if int('9.8') is equal to 10
print("int 9.8 == 10",int(9.8)==10)

# 20. Write a script that prompts the user to enter hours and rate per hour. Calculate pay of the person
hours=int(input('Enter hours of work:'))
rate=int(input('Enter rate per hour:'))
pay_for_person=hours*rate
print('pay_for_person:',pay_for_person)

# 21. Write a script that prompts the user to enter number of years.
# Calculate the number of seconds a person can live. Assume a person can live hundred years

years=int(input('enter the no of years you have lived:'))
print('you have lived:',years*24*60*60)

# 22. Write a Python script that displays the following table
'''1 1 1 1 1 1
   2 1 2 4 8 16
   3 1 3 9 27 81
   4 1 4 16 64 256
   5 1 5 25 125 625'''
print(1,1**0, 1**1, 1**2, 1**3, 1**4)
print(2,2**0, 2**1, 2**2, 2**3, 2**4)
print(3,3**0, 3**1, 3**2, 3**3, 3**4)
print(4,4**0, 4**1, 4**2, 4**3, 4**4)
print(5,5**0, 5**1, 5**2, 5**3, 5**4)