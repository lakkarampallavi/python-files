# if we use the block multiple times--->block using
#  if we use the block multiple times with different inputs--->reusable block

# block means set of tasks/instructions
# to reduce the length of the code

"""
A function is a resuble block of code/statements that perform specific task.
it helps organize code and avoid repetations unnecessarily.

by default function will returns NONE if it is not returning anything specifically.

"""

# STATIC FUNCTION::function which gives always same output without taking any inputs

# def sample():
#     print("hello this is pallavi")

# sample()
# sample()    #here we called the function 2 times

# DYNAMIC FUNCTION::Function which gives different outputs based on the given inputs.

"""
-->while building dynamic functions,we should take inputs.
-->inputs should take in the form of parameters/arguments while using function.

eg: def sample(name,city):   here name and city---->parameters
    print(name,city)

    sample('pallavi','mmp')  pallavi and mmp---->arguments
    sample('nikitha','kld')

###NOTE:count of parameters and arguments should be equal always.
        always position of params and arguments should be match.

--->interpreter will go to the function call intially,then enter inside the function body with thw arguments.

--->in dynamic func we have few types based on how we are passing arguments.
    1.POSITIONAL ARGUMENTS:
##EX:  print(x)
       x=4                   #here position is not defined to execute.

    2.DEFAULT PARAMETERS-->whenever we have default values which shouldnot be changed inside the function
    then we can use these default parameters.
##EX: def function2(x,y,z=20):
          print(x,y,z)
        function(4,5,7)
    -->always default parameter should be end of the parameter.
    -->default parameters can be overwrite if we pass a value through arguments.

    3.ARBITARY ARGUMENTS--->whenever we don't know the count of arguments to be pass the we should use this arbitary arguments.
    all the arguments can be assign to a single parameter in the tuple formate.
    we should add * before the parameter name.

    4.KEYWORD ARBITARY ARGUMENTS()--->whenever we dont know thw specific order of arguments to be follow, then we will pass arguments with variable names
    then those arguments can be assign to single parameter in the form of a dictionary.

"""

# def perform(name,city):
#     print(f"{name} is from {city}")

# perform('pallavi','mmp')
# perform('nikitha','kld')
# perform('deepi')             #here we passed only one argument so it doesn't execute.
# perform('arm','srinidhi')    #here the arguments are mismatched so it doesn't execute.


#  default parameter-EX:

# def function2(x,y,z=20):
#     print(x,y,z)

# function2(4,5,6)

# 1::::
# def student_info(name,city,school="narendra",):
#     print(f"{name} is from {city} and joined in {school}")
# student_info('pallavi','mmp')
# student_info('srinidhi','arm')                            
                                             #this 2 are expls for arbitary
# 2:::
# def billing(item,price,quantity,gst=0.05):
#     total_bill=price*quantity+gst*(price*quantity)
#     print(f"total bill for {item} is {total_bill}")
# billing('idli',35,2)
# billing('dosa',40,3)

# 3:::
# def students(*p):
#     print(p)
# students('nikky','sravi','omya','dekksha')
# students('puppy')
# students('akki','pinku')

# 1.ram 2.lakshman 3.bharath

# def ramayana(**children):
#     print(f"first one is {children['first']},second one is {children['second']},third one is {children['third']}" )
#     # print(children)
# ramayana(first='ram',second='lakshman',third='bharath')

# NOTE::
# whenever we dont know count of args---->*params/args
# whenever we dont know count/order---->**args/params

##### DAY::2 #####

# def demo():
#     print("hello")
#     return 'function ends'
# print(demo())

#  by default function will returns NONE value
# FUNCTION: it is used to reusable  block of the code 

#### EX:
# def sample():
#     print('hello')
#     return 'something'
# print('welcome')  #ignored

# print(sample())

# def sample1():
#     return 'hello'

# x=sample1() #assigning function name/defination to x
# print(x())

# def sample2():
#     return 'iam sample2'

# x=sample2   #iam assigning function name/definition to x
# print(x())

# def sample3():
#     print('hello sample3')
#     return 'byee'
#     print('hhhhhhhh')
# y=sample3

# print(y)
# y()
# print(y())

# we can assign a function to a variable
# a function can be take as value inside the datastrutures like list/tuple
# a function which can pass as a arguments into another function,than that can be called as "callbackfunction".
# a function which will take another function as a argument or return another function then it can be called as "higher order function".


# because of above 4 points---> function in python can be considered as a firstclass functions.

# def fun1():
#     print('iam function1')
# def fun2():
#     print('iam function2')
    
# list1=[fun1,fun2]
# list1[0]()
# list1[1]()

# def fun3():
#     print("iam a function3")
#     return fun2()
# fun3()

# def fun4():
#     return 'iam function4'

# def fun5(abc):
#     print(abc())
#     return 'iam function 5' 

# print(fun5(fun4))

# here fun4 is going as argument into the fun5
# fun5 is taking fun4 as a argument

# we can also define a function without name
# a function without name can be called as argument function
# to define anonymous function in python we have to use lambda keyword
# for short logical problems/single lineof codes, we can use lambda function
# in lamdba function by default it will return values without using rturn keyword

# syntax:
# ------
# fun1=lambda param:logic

# def sample():
#     return "hello"
# print(sample())

# lambda  function without parameters
# fun2=lambda : 'hello'
# print(fun2())

# lamdba function with single params
# fun3=lambda x:x
# print(fun3(10))

# # lambda function with multiple params
# fun4=lambda x,y:x-y
# print(fun4(5,7))

# fun5=lambda x,y=5 : x+y
# print(fun5(4,6))

# fun6=lambda *x:x[0]+x[1]+x[2]            #for adding
# print(fun6(1,2,3))

# fun7=lambda **x:x
# print(fun7(first=4,second=2,third=7))

###RECURSIVE FUNCTION:
"""
a function being called by itself on a particular condition is called recursion process.
and that function can be called as recursive function.
1.default params
2.position args
3.arbitary args
4.keyword-arbitary
5.keyword-args
6.higher order
7.callback
8.anonymous using lambda
9.recursive function 
"""

# num=123

# rev=0
# if num<0:
#     num=num*-1  
# num1=num                     #here negative values becomes positive values and prints the value as +ve
# while num!=0:
#     ld=num%10
#     rev=rev*10+ld                    #for this it only shows the boolen values
#     num=num//10
# print(rev)
# if num==rev:
#     print("it is a palindrome")
# else:
#     print("it is a palindrome")



# def reverse(num):
#     rev=0
#     if num<0:
#         num=num*-1  
#         num1=num 
#     while num!=0:                  
#       ld=num%10
#       rev=rev*10+ld                   
#       num=num//10
#     print(rev)

# reverse(456)
# reverse(789)

# write a function to add 3 numbers

# def addition(a,b,c):
#     return a+b+c
# print(addition(1,2,3))
# print(addition(5,7,3))

# write a function tp print multiplication table of given input

def m_table(num):
    for x in range(1,11):
        print(f"{num} * {x} = {num*x}")
    return f'{num} table printed'
print(m_table(4))

# write a function to print numbers for given range
def numbers(x1,x2):
    for i in range(x1,x2):
        print(i)
numbers(1,11)
numbers(20,31)



