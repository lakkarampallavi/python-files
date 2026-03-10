# x=10      #global x

###EPL:

# def func():
#     # print(x)
#     x=15    
#     print(x)            #local x
# func()
 
 ###EXPL::

# def outer():
#     x=10                  #enclosed scope
#     def inner():
#         x=5
#         print(x+2,'from inner function')
#     inner()
#     print(x*3,'from inner function')
# outer()

# 1.if i try to access x variable
# a.function first will check inside the function

"""
SCOPE MODIFIERS:
these are the keywords which will change scope of the variables.
1.global--->change local to global.
2.nonlocal--->it will change enclosed to local.

"""

# def func1():
#     global x
#     x='hello'
#     print(x)
# func1()
# print(x)

# ip1='data'
# def func1():
#     global ip1
#     ip1='science'
#     print(ip1,'from the function')
# func1()
# print(ip1,'out of the function')

"""
to access local variable from outside
to update global variable from inside of the func 
"global" keyword is used

"""

# def outer():
#     x=125
#     def inner():
#         nonlocal x 
#         x=5
#         # print(x+5)
#     inner()
#     print(x)
# outer()

"""
to update outer function variable from inner function which is having 
enclosed scope we can use nonlocal scope-modifier
"""

# x=12
# def func1():
#     global x #accessing global x
#     x=5        #updating global x from 12 to 5
#     print(x,'from func1')
#     def func2():
#         global x               #ekkada global x outer lo unna value 12 ni replace chestadhi with 6 ok.
#         x=6
#         print(x,'from func2')
#     func2()
# func1()
# print(x)


   



