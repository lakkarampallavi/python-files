"""
STRINGS:group of characters enclosed in between single or double quotes "" or ''
to define  multiline string---->""""""
"""
#### STRING SLICING:

### EX:

# str1="something is fishy"

# print(str1[5:18])  #string slicing starts at 5 and ends at 17
# print(str1[:12]) #string slicing starts at 0 and ends at 11
# print(str1[:]) #string slicing starts at 0 and ends at last index
# print(str1[3:12:4]) #string slicing starts at 3 and ends at 11 by taking 4 steps at a time,skips every single character
# print(str1[-10:-3])  #it starts from left to right by using negative index
# print(str1[-3:-10:-1])

# print(str1[::-1])           #print the string in reverse
# print(str1[::-2])           # it skips 2 characters
# print(str1[::2])            # it skips the 2 character from right to left

"""
operations on strings
+(concatination), *(repetation)
"""

# EX:

# str1="hello"
# #str2="python"
# str2='3'                    #here 3 is a string so it concatenate
# print(str1+str2)            # it add only string to string but not with the int by using + operator.

# str1="python"
# str2=2
# print(str1*str2)              #it add only integer to string and makes the string double as per the interger by using * operator.

"""
SPACE REMOVING FOR THE STRING:

starting space(leading space) and ending space(trailing space) can be removed.
-->to remove leading space--->lstrip()
-->to remove trailing space--->rstrip()
-->to remove both--->strip()

this method doesn't modify the existing string will returns te new string by removing spaces
"""

# username="pallavi 123   "
# print(len(username))
# x=username.strip()
# print(len(x))
# print(username)
# print(len(username))

# username="        i love my india"
# print(username)
# print(username.strip('*'))

# username1="***pallavi##**"
# print(username1)
# print(username1.strip('*'))
# op=username.lstrip()
# op1= op.rstrip()
# print(len(op))
# print(len(op1))
# print(username.strip())

"""
finding substrings from the given string:
find()--->str.find(substring) or str.find(substring,start,end)
-->returns the index num of first occurance of substring,if not then returns -1

index()--->str.index(substring) or str.index(substring,start,end)
-->returns the index num of first occurance of substring, if not then return value error.

rfind()--->str.rfind(substring) or str.rfind(substring,start,end)
-->return the index num of the last occurance of substring by searching from right to left.
if not returns -1

rindex()--->str.rindex(substring) or str.rindex(substring,start,end)
-->return the index num of the last occurance of substring by searching from right to left.
if not returns value error
"""

str1="PYTHON IS EASY Easy"

# op=str1.find('Ea')
# print(op)

# op=str1.find('E',11)
# print(op)

# op=str1.find('s',5,9)
# print(op)

str1="PYTHON IS EASY Easy"

# op=str1.index('E')
# print(op)

# op=str1.rfind('s')
# print(op)

# op=str1.rindex('S')
# print(op)

"""
counting substrings n given string

count()--->used to count the substring from given string
str.count(substring)
     OR
str.count(substring,start,end)

"""
# str1="PYTHON PYTHON JAVA JS PYTHON"

# op=str1.count('TH',2)
# print(op)

"""
splitting the string

to split the string into multiple partitions we can use "split()".
this will return in the form of "list".
splitting can be happened with the help of seperate which should be available in given string
by default it consider space as a seperator if any space available in given string.
first arg---> act as a seperator
second arg--->num of sunstring to be splitted
"""

# EX:

# str1='DO SOMETHING GREAT*FROM*TODAY'
# op=str1.split('*',3)
# print(op)


"""
units-->1-100--->2rs/unit
units-->1-200--->1st 100--->2rs and >100--->3rs
units--->>200-->100x2+100x3+150x5
"""

# units=int(input('enter the units:'))
# if units<100:
#     total_bill=units*2
#     print(f"ur electricity bill is {total_bill}")
# elif units<200:
#     total_bill=(units-100)*3+100*2
#     print(f"ur electricity bill is {total_bill}")
# else:
#     total_bill=(units-200)*5+100*3+100*2
#     print(f"ur electricity bill is {total_bill}")


#upper()--->converts string to uppercase
# lower()--->converts string to lowercase
# isupper()
# islower()


# EX:
# str1="hello"
# str2=' do something great'
# print(str1.upper())
# print(str1.lower())
# print(str1.isupper())
# print(str1.islower())             #if string is lower then is gives"true"
# print(str1.capitalize())          # here it makes the fst letter as capital
# print(str2.title())          #it shows every fst letter of each word as capital


# replace()--->used to replace the old-string to new-string.

# x='hello everyone hello everyone hello'
# op=x.replace('everyone','hi',1)
# print(op)

str1='welCoME'
op=str1.swapcase()          #it converts the uppercase letters into lowercase letters visversa
print(op)

