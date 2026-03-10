# normal statements-->stmts which executes without depending on any condition are said to be normal statements
# conditional statements-->stmts which executes based on conditions are said to be conditional stmts
"""
1.simple-if-->
               if condition:
                   print()
2.if-else
3.if-elif-else
4.nested-if
"""
# EXAMPLES

# print("iam a normal statement1")
# print("iam a normal statement2")
 # making condition directly true
# if 3!=3:
#     print("iam a conditional statement1")
  #decision is depends on expression(hardcoded)
# if 2==2:
#     print("iam a conditional statement2")
  # executes when condition is true
# if ' ':
#     print("hello world")
# print("welcome everyone")                o/p:hello world
#                                             welcome everyone

# if False:
#     print("hello world")
# print("welcome everyone")

# if False:
#     print("true statements")
# else:
#     print("false statements")

#Q: if subscription is available then watch ott otherwise please do subscribe

# subscribed=False
# if subscribed:
#     print("watch ott webseries")
# else:
#     print("plese do subscribe")

#Q: if profile is public then follow directly else make a request

# is_profile_public=False
# if is_profile_public:
#     print("follow directly")
# else:
#     print("make a request")

#DEF: whenever we want to check multiple conditions then we use if-elif-else

# Q:if candidate selected then send offer letter
# rejected send rejection mail if hold send mail that he is on hold

# EXAMPLE-1:

# is_selected=False
# is_rejected=True
# is_on_hold=False
# if is_selected:
#     print("send offer letter")
# elif is_on_hold:
#     print("wait for futher updates")
# elif is_rejected:
#     print("send rejection mail")
# else:
#     print("choose another job")

# EXAMPLE-2:

# is_movie_avaiable=False
# is_seats_avaiable=True
# is_function=False
# if is_movie_avaiable:
#     print("go and watch movie")
# elif is_seats_avaiable:
#     print("book the tickets")                    my first prgm:
# elif is_function:
#     print("then attend the function")
# else:
#     print("sit at home")

# EXAMPLE-3:

# sql=False
# excel=False
# powerbi=False
# python=True
# if sql and excel and powerbi and python:
#     print("become a data analyst") 
# elif sql:
#     print("become a sql delevoper")
# elif excel:
#     print("become a excel developer")
# elif powerbi:
#     print("become a powerbi developer")
# else:
#     print("become a python developer")

# NESTED-IF-->if we want to insert a condition in another condition(either if they are true or false).
# we can use multiple ifs inside a if or else

"""
if condition1:
  if condition T1.1:
     print("statementT1)
  else:
    if condition F1.1:
    print("statementF1)


if condition1:
  if condition T1.1:
     print("statementT1)
  else: 
    print("statementF1)
elif condition2:
    if condition T2.1:
        print("statementT2)
    else:
        print("statementF2)
else:
    print("default statements)
    
      """


#Q: instagram--->if account is private--->if both are frnds-->u can send message
# if account is public--->send message directly
# if account is private --->both are not frnds-->u can't send message

# is_account_private=True
# are_friends=False
# allow_everyone=True

# if is_account_private:
#     if are_friends:
#        print("can send message directly")
#     else:
#          print("can not send a message directly")
# else:
#     if allow_everyone:
#         print("anyone can send message without following")
#     else:
#         print("only frnds can send mesage until he/she accept ur message request")

#Q: first we will check whether they are frnds or not
# if they are frnds-->directly send message
# if they are not frnds-->need to check account is private or public
# if account is private-->can't send msg directly wirhout following
# if account is public-->need to check allowing everyone or not
# if allows everyone then send message
# if not only frnds can send message until they accept ur msg request

# is_account_private=True
# are_friends=False
# allow_everyone=True

# if are_friends:
#     print("send message directly")
# else:
#     if is_account_private:
#         print("they can't send message directly")
#     else:
#         if allow_everyone:
#             print("everyone can send message")
#         else:
#            print("only frnds can send the message until they accept ur message request")


# Q:if purchase amount is greater than or equal to 500 then delivery will be free 
# if not then delivery fee will be charges 50rs by default
# purchase amount should be calculated based on the item price and quantity
# if distance is more tham 3kms then need to add 10rs extra

# price=int(input("enter the price"))
# quantity=int(input("enter the quantity"))
# purchase=price*quantity
# distance=int(input("enter the distance:"))

# if distance<=3 and purchase>=500:
#     print("no charges for delivery")
# else:
#     if purchase<500:
#         if distance>3:
#             print("extra 50r will be charged")


#practice Task:1

# credited bills management scenario:
# spend money if we have enough limit
# pay the bills as per the amount

# 1.limit available
# 2.spending amount--->checks the limit and can spend the amount 
# once u spend the amount -->then limit should be reduced and due amount should be increase.
# 3.pay the bill-->limit should be increase and due should be reduced.

available_limit=int(input("enter the available limit :"))
spend_amount=int(input("enter the spending amount:"))
due_amount=int(input("enter current due amount"))

if spend_amount <= available_limit:
    available_limit -= spend_amount
    due_amount += spend_amount
    print("spending successfully")
else:
    print("in-sufficient credit limit")

pay_amount=int(input("enter payment account:"))

if pay_amount <= due_amount:
    available_limit += pay_amount
    due_amount += pay_amount
    print("payment successful")
else:
    print("payment amount exceeds due")

    print("final account status")
    print("available limit:",available_limit)
    print("due_amount:",due_amount)

    
#####completed#####



