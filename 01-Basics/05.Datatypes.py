''' Datatypes in python. it is a clasification of data which tells,
 the type of data that can be stored in a variable.
 python has several built-in datatypes, including:
    1. Numeric types: int, float, complex
    2. Sequence types: list, tuple, range
    3. Text type: str
    4. Set types: set, frozenset
    5. Mapping type: dict
    6. Boolean type: bool'''

#Exercises
first_name='Moulali' #string
last_name='Shaik'    #string
full_name='Shaik Moulali'
age=20               #integer
percentage=99.9      #float
hardworking=True     #boolean
complex_number=2+3j #complex
is_student=True
is_employed=False
is_married=False
year_of_birth=2007

#typechecking of variables

print(type(first_name))
print(type(last_name))
print(type(full_name))
print(type(age))
print(type(hardworking))
print(type(percentage))
print(type(complex_number))
print(type(is_student))
print(type(is_employed))
print(type(is_married))
print(type(year_of_birth))

'''casting of variables
casting is the process of converting a variable from one datatype to another.
python provides several built-in functions for casting, including:
 int(), float(), str(), bool(), complex()'''
#int to float
int_age=20
print(int_age)
int_roll_number=34
print(int_roll_number)
int_percentage=85
print(int_percentage)
print('float_age: ',float(int_age))
print('float_roll_number:',float(int_roll_number))
print('float_percentage:',float(int_percentage))

#float to int
float_percentage=85.33333
print(float_percentage)
float_pi=3.14159
print(float_pi)
print('int_percentage:',int(float_percentage))
print('int_pi:',int(float_pi))

#int to str
int_age=20
print(int_age)
int_mobile_number=7013780825
print(int_mobile_number)
print('str_age:',str(int_age))
print('str_mobile_number:',str(int_mobile_number))

#string to list
first_name='Shaik Moulali'
print(first_name)
print('List',list(first_name))

#EXERCISE 2
print(len(first_name))
num_one=5
num_two=4
result=num_one + num_two
subtract_result=num_one-num_two
product_result=num_one*num_two
division_result=num_one/num_two
remainder_result=num_one%num_two
exp=num_one**num_two
floor_division=num_one//num_two
area_of_circle=3.14*30**2
circumference_of_a_circle=2*3.14*30
print('num_one:',num_one)
print('num_two:',num_two)
print('result:',result)
print('subtract_result:',subtract_result)
print('product_result:',product_result)
print('division_result:',division_result)
print('remainder-result:',remainder_result)
print('exp:',exp)
print('floor_division:',floor_division)
print('area_of_circle:',area_of_circle)
print('circumference_of_a_circle:',circumference_of_a_circle)

#taking input from user and calculating area of circle
radius=float(input('Enter the radius of the circle:'))
area_of_circle=3.14*radius**2
print('area_of_circle',area_of_circle)

#comapring the length of first_name and last_name
if (len(first_name) > len(last_name)):
    print('first_name is longer than last_name')
elif (len(first_name) < len(last_name)):
    print('last_name is longer than first_name')
else:
    print('first_name and last_name are of equal length')