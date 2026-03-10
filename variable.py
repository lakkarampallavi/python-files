print(25)

print("hello world") 

#DEF: a variable is a name of the container which stores a value/data/inforamation
# why should we store the value into the variable?
# for reusing within the code itself

x=25       assigning
x="hello"  re-assigning                         o/p:hello
print(x)

# INFO:variable name can startwith A-Z,a-z,_ but not with digits and any other speccial character
# variable names are CASE SENSITIVES
# should not contain any spaces
# should not use keywords as a variable names
# meaningfull variable names(name,gender,user_name)are preferable than normal names like x1,y1

# NOTE:

# python will change the type of the variable automatically/dynamically as per the value we assign
# so python can be consider as DYNAMICALLY TYPED LANGUAGE.
# type()-->used to know the type of the value/data which is assigned to a variable.

student_name_1="vaishali"
student_name_2="akshitha"
student_name_3="vaishnavi"

student_1_rollno=25
student_2_rollno=35
student_3_rollno=40
print(type(student_3_rollno))

student_3_rollno="seven"
print(type(student_3_rollno))

student_aggregate_1=2.5
student_aggregate_2=3.9
student_aggregate_3=4.7
print(type(student_aggregate_3))

# till now programmer was assigned value to the variable.but now i want to allow my user to give his value
# for that i can use input()
# the value which we are taking through input method always consider as a STRING.
 
# EXL-1:
user_name=int(input("enter the value :"))

print(user_name)
print(type(user_name)) 

# EXL-2: 

first_name=input("enter the firstname :")
last_name=input("enter the lastname :")
print(first_name)
print(last_name)
print(type(first_name))
print(type(last_name))

print(first_name*last_name)

# EXL-3:

value1=int(input("enter first value:"))
value2=float(input("enter second value:"))
print(value1)
print(value2)
print(value1+value2)
 
# EXPL:

a=5
b=10.2
c=a+b
print(c)
print(type(c))

# c type is changing automatically as per the result.
# here type conversion happening internally then this can be called as IMPLICIT TYPE CONVERSION.
# (WITHOUT MANUALLY)

# if we do type conversion manually then it can be called as EXPLICIT TYPE CONVERSION

# int()---> converts string to int
x="25"
y=str(x)
print(y,type(y))

# float()--->converts string to float
# str()--->converts int/float to string
# bool()--->generates boolean values

x=25
y=bool(x)
print(y)                                           o/p:True

#  NOTE:
# x=25--->bool(x) gives True
# x=-25--->bool(x) gives True
# x=0--->bool(x) gives False
# X="hi"-->bool(x) gives True
# X=" "-->bool(x) gives True
# X=""-->bool(x) gives False

x,y,z=2,3,5
print(x)
print(y)
print(z) 

# DEF:formatting string used to format a string in different manner. indicates with "f"

# ex:

user_name="pallavi"
role="student"
location="mamidipally"

print(f"{user_name} is a {role} living in {location}")

