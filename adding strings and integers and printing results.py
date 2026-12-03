# This is our python program, uploaded to Github on December 3rd 2026.

Python 3.10.0 (tags/v3.10.0:b494f59, Oct  4 2021, 19:00:18) [MSC v.1929 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
print ("Hello all mans")
Hello all mans
x="5"
y=7
x+y
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    x+y
TypeError: can only concatenate str (not "int") to str
int x+y
SyntaxError: invalid syntax. Perhaps you forgot a comma?
int(y)+(x)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    int(y)+(x)
TypeError: unsupported operand type(s) for +: 'int' and 'str'

x=5
int(y)+(x)
12
y+x
12
int(y)+int(x)
12
age = input("Enter your age")
Enter your age 25
age
' 25'
age > 18
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    age > 18
TypeError: '>' not supported between instances of 'str' and 'int'
print("you are " = + age)
SyntaxError: expression cannot contain assignment, perhaps you meant "=="?
age=int (age)
age
25
#prints "you are (age)".
print("you are" = + age)
SyntaxError: expression cannot contain assignment, perhaps you meant "=="?
print("you are" = + 'age' + "  years old")
SyntaxError: expression cannot contain assignment, perhaps you meant "=="?
print("You are" = + str(age) + "  years old.")
SyntaxError: expression cannot contain assignment, perhaps you meant "=="?
age > 18
True
age=int(age)
print("You are", + str(age) + "years old.")
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    print("You are", + str(age) + "years old.")
TypeError: bad operand type for unary +: 'str'
print("You are" + str(age) + "years old.")
You are25years old.
print("You are ", + str(age) + " years old.")
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    print("You are ", + str(age) + " years old.")
TypeError: bad operand type for unary +: 'str'
print("You are " + str(age) + " years old.")
You are 25 years old.
print("You are " + str(age) + " years old.")print("You are " + str(age) + " years old.")print("You are " + str(age) + " years old.")print("You are " + str(age) + " years old.")print("You are " + str(age) + " years old.")print("You are " + str(age) + " years old.")
SyntaxError: invalid syntax. Perhaps you forgot a comma?
