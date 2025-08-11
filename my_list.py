#Create an empty list in Python
my_list =[]

#Append
#Adds the entire object as one element at the end of the list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

print(my_list)

#iNSERT
#addS an element at a specific position in a list
my_list.insert(1,15)
print(my_list)


#Extend
#Adds each element of the iterable individually to the list
my_list.extend([50,60,70])
print(my_list)

#Removes the last element
my_list.pop()
print(my_list)

#Lists in ascending order.
my_list.sort()
print(my_list)

#find the position of 30 in the list
index_30 = my_list.index(30)
print(index_30)