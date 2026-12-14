# dictonary = a collection of key-value pairs. ordered and unchangeable. allows duplicate values but not duplicate keys.

capitals = {
    "USA": "Washington DC", 
    "India": "New Delhi",
    "China": "Beijing",
    "Russia": "Moscow"
}

#print(dir(capitals)) # dir() function returns all the methods and attributes of the specified object, without the values.
#print(help(capitals)) # help() function returns the documentation of the specified object, function, class, method or module.
print (capitals.get("USA")) # get() method returns the value of the specified key.
print (capitals.get("India")) # get() method returns the value of the specified key.
print (capitals.get("China")) # get() method returns the value of the specified key.
print (capitals.get("Russia")) # get() method returns the value of the specified key.

if capitals.get("Russia"):
    print("The capital exists")
else:
    print("The capital does not exist")

capitals.update({"Germany": "Berlin"}) # update() method updates the dictionary with the specified key-value pairs.
print(capitals)