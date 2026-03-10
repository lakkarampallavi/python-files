# whenever we need to implement as per the dataset-->we can consider the size of the data
# starting,repeating until condition gets satisfy
# ITERATION:when the action is completed

# list=["tank1","tank2","tank3","tank4"]

# task is to fill every tank

# for x in list:
#     print(f"filling the water in {x}")



# friends=["vaishali","akshitha","prajwala","vaishnavi","loukika","anjali","divya"]
# count=0
# for friend in friends:
#     count+=1
#     print(f"{friend}index is {count-1}")


 
# list=[1,2,3,4,5,6,7,8,9,10]
# for num in list:
#     print(f"2 x {num} = {num*2}")



#    student_info=[
#               {"name":"akshi","rollno":"wdn7ydkjd"},
#               {"name":"prajju","rollno":"hudey6e6yh2"}
#                ]
#         for students in student_info:
#             print(students["name"])


# data set of 10 students with marks 3 toppers,3 average students,4 below average.
# students =[ 

# {"id":1,"name":"vaishali","score":90},
# {"id":2,"name":"akshitha","score":92},
# {"id":3,"name":"prajwala","score":80},
# {"id":4,"name":"vaishnavi","score":57},
# {"id":5,"name":"loukika","score":63},
# {"id":6,"name":"anjali","score":74},
# {"id":7,"name":"divya","score":68},
# {"id":8,"name":"deekshitha","score":91},
# {"id":9,"name":"padma","score":88},
# {"id":10,"name":"shravani","score":82},

# ]
# print(students)

# TASK-1::::::

# reels analysis
# task list of reels information based on few categories
# movies,travels,tech,food,cringe with super-viral/viral/general as per the below
#  conditions:
# 1.likes>=20k then super-viral
# 2.likes>=10k then viral
# 3.likes<=10k then general


# reels=[
#       {"id":1,"likes":25000,"category":"movies"},
#       {"id":2,"likes":30000,"category":"travels"},
#          {"id":3,"likes":10000,"category":"tech"},
#              {"id":4,"likes":8500,"category":"food"},
#                  {"id":5,"likes":12000,"category":"cringe"}

# ]
# for reel in reels:
#     likes=reel["likes"]
#     if reel["likes"]>=20000:
#      reel["status"]= "super-viral"
#     elif reel["likes"]>=10000:
#      reel["status"] ="viral"
#     else:
#         reel["status"]="general"
#         print(reels)


#### TASK-2 ####

# print the numbers frm 1 to 30
# if num is divisible by 2 then print num-fizz
# if the num is divisible by 5 then print num-buzz
# if num is divisible by 2 and 5 then print num fizz-buzz

# for i in range(1,30):
#     if i%2==0 and i%5==0:
#         print("fizz-buzz")
#     elif i%2==0:
#        print("num-fizz")
#     elif i%5==0:
#         print("num-buzz")
#     else:
#       print(i)


# DAY--->3


# for x in range(2,5,2):
#   print(x)


# 1.to print numbers from 10 to 40
# for x in range(10,41)
# print(x)

# step value is considering +1 by default

# to print frpm 40 to 10
# for x in range(40,9,-1):
#    print(x)

# sum of all numbers from 1 to 10.

# sum=0
# for x in range(1,11):
#   sum=sum+x
#   print(x)
#   print(sum)


#  sum of squares of all numbers from 1 to 10. 
# sum=0
# for x in range(1,11):
#    sum=sum+x**2
#    print(x)
#    print(sum)

#  print squares of all numbers in given range.

# 5---->10
# SQUARE OF 5 IS 25
# SQUARE OF 6 IS 36
# square of 7 is 49
# square of 8 is 64

# starting_value=int(input("enter the  start value:"))
# ending_value=int(input("enter the end value:"))

# for i in range(starting_value,ending_value+1):
#     print(f"square of {i} is {i**3}")


    # PRINT ONLY VOWELS IN THE STRING

# str="datascience"
# seq='aeiouAEIOU'
# count=0
# for char in str:
#     print(char)
#     if char in seq:
#         count+=1
#         print(char)
#         print(f"{count} vowels are available in the given string")

        
# str="madam"

# str1='seven-hours'
# print characters in reverse:

# for char in range(len(str1)-1,-1,-1):
#     print(str1[char])


#  reverse the string and print it:
# rev=""
# for char in range(len(str1)-1,-1,-1):
#     print(char)
#     rev+=str1[char]
# print(rev)
# if(str1==rev):
#     print("it is a palindrome")   
# else:
#      print("it is not a palindrome") 

# set1={1,4,6,'hello','pallavi',23,13}
# for x in set1:
#     print(x)

# for x in range(len(set1)-1,-1,-1):
    # print(set1[x])
    # print(x)

# we can't access the values in the set using indexes.

#### WHILE LOOP ####
""" 
when we need to execute statements in a loop until the condition is true,then we can go for while loop.
when count of iteration is not known then we can go for while loop.

SYNTAX:

while condition:
   set of statements

this will execute the statements in a loop or infinite loop until condition becomes fail.
"""

# for num in range(1,11):
#     print(num)

# with in the syntax of for loop we have where we start and where we stop.
# if in while loop--->starting and updating rules we need to write seperately.which are not a part of the syntax.
 
#### EXPL:
# num=0
# while(num<=10):
#     print(num)
#     num=num+1

# num=1
# while True:
#     print(num)

# str1="welcome"
# x=0
# while x<=len(str1)-1:
#   print(str1[x])  
#   x+=1

# 0--->0<=6--->0--->1
# 1--->1<=6--->1--->2
# 2--->2<=6--->2--->3


# 6--->6<=6--->6--->7
# 7--->7<=6

# x=len(str1)-1
# while x>=0:
#     print(str1[x])
#     x-=1

# rev=""
# x=len(str1)-1
# while x>=0:
#     print(str1[x])
#     rev+=str1[x]
#     x-=1
    
# x=6--->x>=0--->rev='e'--->x=5
# x=5--->x>=0--->rev='em'--->x=4
# x=4--->x>=0--->rev='emo'--->x=3
# x=3--->x>=0--->rev='emoc'--->x=2
# x=2--->x>=0--->rev='emocl'--->x=1
# x=1--->x>=0--->rev='emocle'--->x=0
# x=0--->x>=0--->rev='emoclew'--->x=-1
# x=-1--->x>=0--->ends

# num=1254

# print(num[2])
# print(125%10)

# 1.1254--->needs to print last digit 4
# 2.make 1254--->12

# 12----> print 1
# make 2 and print 2 

num=4731
ld1=num%10
print("ld1:",ld1)
rn1=num//10                               #didn't understood
print("rn1:",ld1)
rn2=rn1//10
print("rn2:",rn2)



