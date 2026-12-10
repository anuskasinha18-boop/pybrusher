friends=["Apple","Orange",5,345.06,False,"Akash","Rohan"]
#strings are immutable 
#but list can be changed
# lists are MUTABLE
print(friends[0])

friends[0]="Grape"
print(friends[0])
#strings always return a new string after changing with methids like capitalise
#in lists when we use functions to change it it actually changes the main list inplace of returning the new list so that is why no return function like print is required 


l1=[1,34,62,2,6,11]
#sort for lists
#reverse for lists 
l1.insert(2,33333)#Insert  33333 such that its indec=x in the list id 3
value=l1.pop(3)
print(value)
print(l1)
l1.remove(34)
print(l1)