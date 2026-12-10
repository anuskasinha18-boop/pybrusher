d={} #empty dictionary


marks={
    "Harry":100,
    "Subham":56,
    "Rohan":23
}
print(marks,type(marks))
#dictionaries are mutable 
#cannot contain dup keys
#it is indexed
#update is used to update the keys and values 
print(marks.get("Harry2"))#prints none 
print(marks["Harry2"]) #Prints error 
