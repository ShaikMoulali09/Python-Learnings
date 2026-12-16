# Python syntax refers to the rules that determine how Python programs must be written.
#these are programming rules
print("Hello, World!" ) #valid syntax
print("Hello, World!")  #invalid syntax it has a missing closing parenthesis

#Rule 1: Python is case-sensitive - Uppercase and lowercase letters are treated differently
A= "apple"
a= "anatomy"
print(A) #prints apple
print(a) #prints anatomy

#Rule 2: Statements usually end with a new line - In Python, you generally write one statement per line.
name = "moulali"
age = 20
print(name)
print(age)

#Rule 3: Parentheses must match - Python uses parentheses, brackets and braces.
print("Hello")

numbers = [10, 20, 30]

student = {"name": "Moulali", "age": 21}

#Rule 4: Strings require quotation marks - You can use single or double quotes.
name = 'Moulali'
language = "python"
print(name)
print(language)

#Rule 5: Comments Comments are notes written inside your code. Python ignores them during execution.

print("Hello world!")#this a is a comment and it helps programmer to understand code better

 
""" Definition: Indentation refers to the spaces at the beginning of a line of code.
It is used to define a block of code.
Unlike many other programming languages,
Python uses indentation instead of curly braces {} to define code blocks."""

if(10>5):
    print("10 is greater than 5") #this line is indented and it is part of the if block

"""Important rules of indentation
1. Use 4 spaces for each indentation level (recommended).
2. Statements inside an if, for, while, or function block must be indented.
3. Maintain consistent indentation.
4. Incorrect indentation can cause errors."""

value=int(input("enter the value: "))
if(value<10):
    print("value is less than 10")
else:
    print("value is greater than or equal to 10")