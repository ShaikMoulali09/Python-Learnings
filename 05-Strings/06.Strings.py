#STRINGS in Python
'''Text is a string data type. Any data type written as text is a string.
 Any data under single, double or triple quote are strings.
 There are different string methods and built-in functions to deal with string data types'''
#string concatenation
#Escape sequene in strings
#string formatting
#Python Strings as Sequences of Characters

first_name='Moulali'
last_name="Shaik"
birth_year='2006'
space=' '
#multiline
multiline_string=('''hello! my name is shaik moulali 
i am an AIML engineer. i am good at python programming''')
print(multiline_string)

''' 2. String concatenation'''
print(first_name + space + last_name)

''' 3. Escape sequence in strings'''
#In Python and other programming languages \ followed by a character is an escape sequence. Let us see the most common escape characters:
# \n: new line
# \t: Tab means(8 spaces)
# \\: Back slash
# \': Single quote (')
# \": Double quote (")
print('Hello,\nworld!')
print('name\tage\tyear')
print('Moulali\t20\t2006')
print("we can only print backslash by doing this:\\")
print("we can print double quotes under double quotes:\"(\\)\"")

print("STRING FORMATTING")
'''4.String formatting means putting values into text so Python can build a message that can change when the values change.'''
# %s - displays values inside text
name = 'Moulali'
age = 20
print('%s is %d years old'%(name,age))
# %d - dispaly whole numbers
rollnumber=34
print("his roll number is %d"%(rollnumber))
# %f - displays the decimal value
accuracy=99
print("his code accuracy is:%f"%(accuracy))
# %.2f - displays the decimal number with specified digits after the decimal
accuracy2=99.9999
print("some times maybe it is :%.2f"%(accuracy2))

''' 5. New Style String Formatting (str.format)'''
num1=54
num2=34
add=('{} + {}= {}'.format(num1, num2, num1+num2))
divide=('{} / {}= {:.2f}'.format(num1, num2, num1/num2))
print(add)
print(divide)

#string
full_name='Moulali shaik'
age = 20
Language='Python'
print('my name is {} and i am {} years old and i am very good at {} programming.'.format(full_name,age,Language))

#f-strings - An f-string is a Python string that can insert variable values or expressions directly into text. 
# The f before the opening quote tells Python to fill in anything inside curly braces {}. 
name='jakeera'
qualification='B-tech 2nd year'
print(f"my sister name is {name}, she is studying {qualification}")

price=5.5
print(f'the price is${price:.2f}')

'''python Strings as Sequences of Characters'''
print('python Strings as Sequences of Characters')
#A Python string is an ordered sequence of characters.
#  “Ordered” means each character has a position,
#  so Python can access them one at a time. 
# Strings, lists, and tuples all keep their items in order.
language='python'
a,b,c,d,e,f=language
print(a)
print(b)
print(c)
print(d)
print(e)
print(f)

print('first_letter:',language[0])
print('letter_at_3:',language[2:3])
print('last_letter:',language[-1])
print('last_index:',len(language)-1)
last_index = len(language) - 1
last_letter = language[last_index]
print(last_letter)
#SLICING
print('first_three:',language[:3]) #pyt
print('last_three:',language[-3:]) #hon
print('first_three:',language[:3]) #pyt
#REVERSING
print('language-reversed:',language[::-1])
#SKIPPING
print('skipped_string:',language[0:6:2])

'''STRING METHODS'''
#There are many string methods which allow us to format strings
print('STRING METHODS')
#1 capitalize(): Converts the first character of the string to capital letter
first_name='moulali'
print('first_name_capitalized:',first_name.capitalize())

#2 count(): returns occurrences of substring in string, count(substring, start=.., end=..).
#The start is a starting indexing for counting and end is the last index to count.
string3='I love python programming'
print('substring_\'o\'_occurences:',string3.count('o'))

#3 endswith(): Checks if a string ends with a specified ending
string3='I love python programming'
print('string_ends_with:',string3.endswith('ing'))

#4 expandtabs(): Replaces tab character with spaces, default tab size is 8. It takes tab size argument
string4='python\tprogramming\tis\tbest'
print(string4.expandtabs(18))

#5 find(): Returns the index of the first occurrence of a substring, if not found returns -1
string5='python programming is best'
print(string5.find('o'))
print(string5.find('l'))

#6 rfind(): Returns the index of the last occurrence of a substring, if not found returns -1
string6='python programming is best'
print(string6.rfind('t'))

#7 format(): formats string into a nicer output
string7='python programming is best'
print(string7.format())

#8 isalnum(): Checks alphanumeric character
string8='pythonprogrammingisbest985626'
print('pythonprogrammingisbest985626 : isalnum =',string8.isalnum())

#9 isalpha(): Checks if all string elements are alphabet characters (a-z and A-Z)
string9='Pythonprogrammingisbest'
print('Pythonprogrammingisbest : isalpha = ',string9.isalpha())

#10 isdecimal(): Checks if all characters in a string are decimal (0-9)
num10='\u00B2'
print('\u00B2 isdecimal :',num10.isdecimal())

#11 isdigit(): Checks if all characters in a string are numbers (0-9 and some other unicode characters for numbers)
num11='\u00B2'
print('\u00B2 isdigit:',num11.isdigit())

#12 isnumeric(): Checks if all characters in a string are numbers or number related (just like isdigit(), just accepts more symbols, like ½)
num12='\u00BD' #1/2
print('\u00BD isnumeric:',num12.isnumeric())

#13 isidentifier(): Checks for a valid identifier - it checks if a string is a valid variable name
string13='034_python_Learnings'
print('034_python_learnings isidentifier:',string13.isidentifier())

#14 islower(): Checks if all alphabet characters in the string are lowercase
string14='python programming is best'
print('python programming is best islower:',string14.islower())

#17 isupper(): Checks if all alphabet characters in the string are uppercase
string17='python programming is best'
print('python programming is best isupper:',string17.isupper())

#18 join(): Returns a concatenated string
friends=['Moulali','sharuk','asif','Afreed']
together='#'.join(friends)
print(together)

#19 strip(): Removes all given characters starting from the beginning and end of the string
name= '!!!!@@ Moulalieee @@###'
print(name.strip(' !@#e'))
print(name.lstrip('!@'))
print(name.rstrip('@#'))

#20 split(): Splits the strinsg, using given string or space as a separator
string20='python programming is best'
print(string20.split())

#21 title(): Returns a title cased string
string21='python programming is best'
print(string21.title())

#22 swapcase(): Converts all uppercase characters to lowercase and all lowercase characters to uppercase characters
string22='PyThOn PrOgRaMmInG iS bEsT'
print(string22.swapcase())

#23 startswith(): Checks if String Starts with the Specified String
string23='python programming is best'
print(string23.startswith('pyth'))

#24 replace() - replaces a substring with a given string
string24='python programming is best'
print(string24.replace('best','my favorite programming Language'))

print("EXERCISES ON STRINGS")
#1. Concatenate the string 'Thirty', 'Days', 'Of', 'Python' to a single string, 'Thirty Days Of Python'.
string1 = 'Thirty'
string2 = 'Days'
string3 ='of'
string4 = 'Python'
space = ' '
full_string = string1+space+string2+space+string3+space+string4
print(full_string)

#2. Concatenate the string 'Coding', 'For' , 'All' to a single string, 'Coding For All'.
str1 = 'Coding'
str2 = 'For'
str3 = 'All'
space=' '
Full_string = str1+space+str2+space+str3
print(Full_string)

#3. Declare a variable named company and assign it to an initial value "Coding For All".
company = Full_string

#4. Print the variable company using print().
print('Full_string :',company)

#5. Print the length of the company string using len() method and print().
print('length :',len(company))

#6. Change all the characters to uppercase letters using upper() method.
print('uppercase:',company.upper())

#7. Change all the characters to lowercase letters using lower() method.
print('Lowercase:',company.lower())

#8. Use capitalize(), title(), swapcase() methods to format the value of the string Coding For All.
print('capitalize :',company.capitalize())
print('title :',company.title())
print('swapcase :',company.swapcase())

#9. Cut(slice) out the first word of Coding For All string.
print('First word of \'Coding For All\':',company[:6])

#10. Check if Coding For All string contains a word Coding using the method index, find or other methods.
print('coding in company:',company.find('Coding'))
print('coding in company:',company.index('Coding'))
print('coding in company:','Coding' in company)
print('coding in company:',company.startswith('Coding'))

#11. Replace the word coding in the string 'Coding For All' to Python.
print('replace coding:',company.replace('Coding','Python'))

#12. Change "Python for Everyone" to "Python for All" using the replace method or other methods.
everyone = "Python For Everyone"
print('With replace:',everyone.replace('Python For Everyone','Python For All'))
print('With slice operator:',everyone[:11]+'All')

#13. Split the string 'Coding For All' using space as the separator (split()) .
print(company.split(" "))

#14. "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon" split the string at the comma.
comps = ("Facebook, google, Microsoft, Apple, IBM, Oracle, Amazon")
print(comps.split(','))

#15. What is the character at index 0 in the string Coding For All.
print(company[0])

#16. What is the last index of the string Coding For All.
print(company[-1])

#17. What character is at index 10 in "Coding For All" string.
print(company[10])

#18. Create an acronym or an abbreviation for the name 'Python For Everyone'.
text = "Python For Everyone"
words = text.split()
acronym = ""
for word in words:
    acronym += word[0]
print(acronym)
#short method
text = "Python For Everyone"
print("".join(word[0] for word in text.split()))

#19. Create an acronym or an abbreviation for the name 'Coding For All'.
Text = "Coding For All"
words1 = Text.split()
acronym1 = ""
for word in words1:
    acronym1 += word[0]
print(acronym1)

#20. Use index to determine the position of the first occurrence of C in Coding For All.
string = "Coding For All"
print(string.index('C'))


#21. Use index to determine the position of the first occurrence of F in Coding For All.
print(string.index('F'))

#22. Use rfind to determine the position of the last occurrence of l in Coding For All People.
print(string.rfind('l'))

#23. Use index or find to find the position of the first occurrence of the word 'because' in the following sentence:
#  'You cannot end a sentence with because because because is a conjunction'
Find_because = 'You Cannot end a sentence with because because is a conjunction'
print('because_occurence(find):',Find_because.find('because'))
print('because_occurence(index):',Find_because.index('because'))

#24. Use rindex to find the position of the last occurrence of the word because in the following sentence:
#  'You cannot end a sentence with because because because is a conjunction'
find_because = 'You Cannot end a sentence with because because is a conjunction'
print('because_occurence(rindex):',Find_because.rindex('because'))

#25. Slice out the phrase 'because because because' in the following sentence: 
# 'You cannot end a sentence with because because because is a conjunction'
slice_because = 'You cannot end a sentence with because because because is a conjunction'
print('start index of because:',slice_because.index('because'))
print('start index of is to calculate end of because:',slice_because.index('is'))
print(slice_because[31:54])

#26.Find the position of the first occurrence of the word 'because' in the following sentence: 
# 'You cannot end a sentence with because because because is a conjunction'
text='You cannot end a sentence with because because because is a conjunction'
print('first occurrence of the word \'because\':',text.find('because'))

# 27. Slice out the phrase 'because because because' in the following sentence: 
# 'You cannot end a sentence with because because because is a conjunction'
text2 = 'You cannot end a sentence with because because because is a conjunction'
phrase='because because because'
start=text2.index('because')
end=start+len(phrase)
print(text2[start:end])

#28.Does 'Coding For All' start with a substring Coding?
stringc='Coding For All'
print('Coding For All start with a substring Coding?:',stringc.startswith('Coding'))

#29. Does 'Coding For All' end with a substring coding?
stringc='Coding For All'
print('Coding For All ends with a substring Coding?:',stringc.endswith('Coding'))

#30. '   Coding For All      '  , remove the left and right trailing spaces in the given string.
Strip=   '   Coding For All      '
print('   Coding For All      to ',Strip.strip())

#31. Which one of the following variables return True when we use the method isidentifier():
#30DaysOfPython
#thirty_days_of_python
txt1='30Daysofpython'
txt2 = 'thirty_days_of_python'
print('30Daysofpython : ',txt1.isidentifier())
print('thirty_days_of_python : ',txt2.isidentifier())

#32. The following list contains the names of some of python libraries:
#  ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']. Join the list with a hash with space string.
list1=['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print(' #'.join( list1))
print(' '.join( list1))

#33.Use the new line escape sequence to separate the following sentences.
# I am enjoying this challenge.
# I just wonder what is next.
print('I am enjoying this challenge.\nI just wonder what is next.')

#34.Use a tab escape sequence to write the following lines.
# Name      Age     Country   City
# Moulali   20      India    Guntur
print('Name\tAge\tCountry\tCity')
print('Moulali\t20\tIndia\tGuntur')

#35. Use the string formatting method to display the following:
#radius = 10
#area = 3.14 * radius ** 2
#The area of a circle with radius 10 is 314 meters square.

pi=3.14
radius = 10
area = 3.14*radius**2
print('The area of a circle with radius{} is {:.0f} meters square'.format(radius,area))

#36.Make the following using string formatting methods:
'''8 + 6 = 14
8 - 6 = 2
8 * 6 = 48
8 / 6 = 1.33
8 % 6 = 2
8 // 6 = 1
8 ** 6 = 262144'''


a=8
b=6
print('addition:','{} + {} = {}'.format(a,b,a+b))
print('Subtraction:','{} - {} = {}'.format(a,b,a-b))
print('Multiplication:','{} * {} = {}'.format(a,b,a*b))
print('Division:','{} / {} = {:.4f}'.format(a,b,a/b))
print('Modulus:','{} % {} = {}'.format(a,b,a%b))
print('Floor Division:','{} // {} = {}'.format(a,b,a//b))
print('Square:','{} ** {} = {}'.format(a,b,a**b))