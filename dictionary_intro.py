# comma separated key value pairs encloses within {}
#{key1: value1, key2: value2,.....}

groceries = {"apple": 20, "banana": 10, "orange": 15,"milk":60,"bread": 40}
print(groceries, type(groceries))
print(len(groceries))
print(groceries["apple"])

#dict are mutable, meaning you can add or remove key-value pairs from a dictionary after it has been created.
groceries["banana"] = 12  # updating the value of an existing key

groceries["apple"] = 30  # adding a new key-value pair to the dictionary
print(groceries)

groceries["grapes"] = 25  # adding a new key-value pair to the dictionary
print(groceries)

groceries.update({"mango": 50, "kiwi": 70})  # adding multiple key-value pairs to the dictionary
print(groceries)
groceries["apple"] = 35  # updating the value of an existing key
print(groceries)
# pop() 
groceries.pop("milk")  # removing a key-value pair from the dictionary
print(groceries)

#get()

print(groceries.get("banana"))  # returns the value of the key "banana"
print(groceries.get("guava"))  # returns the value of the key "guava" (which doesn't exist, so it returns None)

#membership operator in , not in
print("banana" in groceries)  # returns True if the key "banana" exists in the dictionary
print("guava" not in groceries)  # returns True if the key "guava" does not exist in the dictionary