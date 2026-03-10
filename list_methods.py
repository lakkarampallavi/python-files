# list=[4,6,7,8,12,25,17]

# op=list[2:4]#starts at 2 and ends before 4
# op=list[1:6:2]#starts at 1 and ends at 5 by taking 2 steps
# op=list[::2]#starts from 0 ends at the end of the list by taking two steps
# op=list[::-1]#prints reverse
# print(op)


"""
1.append()-->adds the "single value" at the end of the list
2.extend()-->adds "multiple elements" at a time to the given list through iterable objects(list/tuple/sets)
3.insert()-->add the value at specific index in the existing list
4.remove()-->removes te first occurance of argument if found.if not throws an error.
5.pop()-->removes the last element from the list if not arg passes.
if arg passes then removes the indexed value as per the arg.
if index not found then throws an error.
pop method will return the value which is removed.
6.clear()-->clears all the elements in the list
7.index()-->returns the index num of first occurance of arg value
8.sort()-->sort the list in ascending order by default 
to sort in descending order we can use "reverse=True" inside the sort method.
9.reverse()-->will reverse the given list.
10.sorted()
11. join()-->it will joins all the elements on the given list with any string 

"""

###EX FOR APPEND:

# list1=['hello','hi','12',15]

# list1.append(4)
# list1.append(4,5) #it wont allow more than one arg
# list1.append([4,6]) #can add as a nested list
# print(list1)
# print(list1[4][1])

# EX FOR EXTEND:

# list1.extend([4,5,6]) 
# list.extend((4,5,6))
# list1.extend({4,5,6})
# list1.extend({'apple','python','java'})
# print(list1) 

#EX FOR INSERT:

# list1=['hello','hi','12',15]
# list1.insert(2,6)                  #it insert 6 in placce of index 2
# list1.insert(2,[45,2])  

# EX FOR REMOVE:

# list1=[4,6,7,8,8,7]
# list1.remove(7)
# print(list1)                #it removes the same element if occurs twice

# EX FOR POP:

# list1=[4,6,7,8,8,7]
# list1.pop(3)             #it removes the element as per the index value
# list1.pop()             #it removes the last element if no args passes
# list1.pop(10)           #if index noy found throws an error
# # op=list1.pop(4)          #it retruns the removed value
# print(op)
# print(list1)   

# EX FOR CLEAR:

# list1=[4,6,7,8,8,7]
# list1.clear()
# print(list1)

# EX FOR INDEX:

# list1=[4,6,7,8,8,7]
# op=list1.index(8)             #it shows the index of 8 value
# op=list1.index(8,0,2)         #here it search 8 in between 0 and 2 index only if it find then it prints else error
# print(op)

# EX FOR SORT:
# list1=[4,6,9,12,6,3,7,8,8,7]    #it sort the values in ascending order
# list1.sort()
# list1.sort(reverse=True)  #sort in descending order
# list1.reverse()
# print(list1)

# EX FOR SORTED:
 
# list1=[4,6,9,2,7,8,8,7]
# list1.sort()
# print(list1)
# op=sorted(list1)
# print(op)

"""
sort method will change the original list
sorted method will not change the original list but returns the new list by sorting it out

"""
# EX FOR JOIN:

list1=['apple','banana','orange','grapes']
op='+'.join(list1)          #it joins the list1 by using + in between those
op=''.join(list1)
print(op)






              