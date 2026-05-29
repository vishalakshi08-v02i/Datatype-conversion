Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> int(9)
9
>>> int(1.2)
1
>>> int("code")
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    int("code")
ValueError: invalid literal for int() with base 10: 'code'
>>> int(3+4j)
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    int(3+4j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
>>> int(True)
1
>>> float(8)
8.0
>>> float(2.3)
2.3
>>> float("python")
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    float("python")
ValueError: could not convert string to float: 'python'
float(4+5j)
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    float(4+5j)
TypeError: float() argument must be a string or a real number, not 'complex'
float(False)
0.0
str(7)
'7'
str(6.5)
'6.5'
str(3+5j)
'(3+5j)'
str("full stack")
'full stack'
str(True)
'True'
complex(6)
(6+0j)
complex(7.6)
(7.6+0j)
complex("Trainee")
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    complex("Trainee")
ValueError: complex() arg is a malformed string
complex(4+5j)
(4+5j)
complex(False)
0j
Bool(6)
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    Bool(6)
NameError: name 'Bool' is not defined. Did you mean: 'bool'?
Bool(5.5)
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    Bool(5.5)
NameError: name 'Bool' is not defined. Did you mean: 'bool'?
bool(6)
True
bool(5.5)
True
bool("codegnan")
True
bool(3+6j)
True
bool(True)
True
