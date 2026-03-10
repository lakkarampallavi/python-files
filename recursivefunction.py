"""
a function being called by itself on a particular condition is called recursion process.
and that function can be called as recursive function.
maximum list for recurrsion is 1000 approximately
"""

# def recu():
#     print('hello')
#     return recu()
# recu()

# printing nums from 10 to 0

# def recu(n):
#     if n>=0:
#        print(n)
#        return recu(n-1)             #it prints from 10 to 1
# recu(10)         

# printing nums from 1 to 10

# def recu(n):
#     if n<=10:
#         print(n)
#         return recu(n+1)       #prints 1 to 10
# recu(1)

# due to recursion-->more memory will be wasted because of more times of calling same function
# so we went to loops instead of recursion

#####task####

# sum of the n nums using the recursion.

# ip=5 op=15
# ip=10 op=?


# def rec1(n):
#     if n==0:
#         return 0
#     else: 
#         return n+rec1(n-1)
# print(rec1(5))
# print(rec1(10))
        
# write a program to print n number if fibonocci series without recursion
 
# n=5
# # 0112358 13 21
# n=int(input('enter num of fibonocci series :'))
# a=0
# b=1
# if n<=0:
#     print('enter positive value')
# if n==1:
#     print(a)
# else:  
#     print(a)
#     print(b)
#     for x in range(3,n+1):
#         c=a+b
#         print(c)
#         a=b
#         b=c

"""
count of characters in given string
str1=hello python

"""
# dict1={}
# str1="hello python"
# for char in str1:
#     if char in dict1:               #if char is present then it add +1
#         dict1[char]+=1
#     else:
#         dict1[char]=1
#     # print(char)
# print(dict1)
  
# counting the charecters

# def count_of_chars(str1):
#     dict1={}
#     for char in str1:
#         if char in dict1:               #if char is present then it add +1
#            dict1[char]+=1
#         else:
#            dict1[char]=1
#     print(dict1)
# count_of_chars('hello world')
# count_of_chars('something')
# count_of_chars('awesome')

# {h:2,e:1,l:2,0:2,p:1,y:1,t:1,n:1... }

# def count1(str1):
#     checked=""
#     for i in str1:
#         if i in checked:
#             continue
#         count=0
#         for j in str1:
#             if i==j:
#                 count=+1
#         print(i,count)
#         checked+=i

# count1('BANANA')
    
"""
i=b
count=0
j=a                   #if i matches j then the count is incremented by 1, it checks every character
if i=j:
"""
"""
compare two strings and print common characters from both
1.hello,hi---->h
2.chill,check---->ch
3.vaishali,vaishnavi---->vaishai"""

# def compare(str1,str2):
#     checked=''
#     for char1 in str1:
#         if char1 in checked:
#             continue
#         for char2 in str2:
#             if char1==char2:
#                 print(char1)
#                 break
#             checked+=char1
# compare('vaishali','vaishnavi')

#####task1#####

# "abc"--->it should print all pairs of chars
# s="abc"
# for i in s:
#     for j in s:
#         print(i+j)
# o/p-->
"""
aa
ab
ac
ba
bb
bc
ca
cb
cc
"""
#####task2#####
# list1=['apple','banana','orange','grapes']
# o/p=['elppa','ananab','egnaro','separg']