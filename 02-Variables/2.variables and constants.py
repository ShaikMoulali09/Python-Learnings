'''variables and constants:
in this file we will learn about variables and constants in python
variables are used to store data values,
variables store data in the computer memory and can be changed during program execution.

Rules for naming variables:
1. Variable names must start with a letter (a-z, A-Z) or an underscore (_).
2. Variable names can contain alpha numeric characters and underscores(A-z,0-9,_).
3. Variable names are case-sensitive (e.g., firstname, FirstName, FIRSTNAME are different).
4. Variable names cannot be a reserved keyword in python (e.g., if, else, while, for, etc.)
5. Variable names cannot start with a number (e.g., 1variable is invalid).'''
#declaring variables and assigning values
first_name = "Moulali"
last_name="Shaik"
city="Guntur"
_age='20'
hobbies="Coding"
#printing variable values
print('firstname:', first_name)
print('lastname:', last_name)
print('city:', city)
print('age:', _age)
print('hobbies:', hobbies)

#declaring multiple varables and values in single line
first_name, last_name, city, _age, hobbies = "Moulali", "shaik", "guntur", '20', "Coding"
print(first_name, last_name, city, _age, hobbies, sep=', ') #printing variable values in single line with comma separator


"""constants in python are  variables 
whose values are not supposed to change during program execution.
these are usually defined at the beggining of the program 
and are written in uppercase letters to indicate that they are cannot be changed.
Python does not have built-in constant types, 
but by convention, we use uppercase variable names
 to indicate that they should be treated as constants.""" 

age=20
name="Moulali"

#constants
PI=3.14
GRAVITY = 9.8
SUNRISE = "always in the east"

print('age:', age)
print('name:', name)
print('PI:', PI)
print('GRAVITY:', GRAVITY)
print('SUNRISE:', SUNRISE)

# by using final keyword we can make a variable constant in python
from typing import Final
pi:Final=3.14 # this variable is now a constant and cannot be changed 
#and it is for type checking purpose only 
# the final is not a restriction enforced by the python interpreter
#Think of Final as a warning to the developer, not a lock on the variable.
print('pi:',pi)