from fstring import language

s1 = "Python is Fun"
print(s1[0])
print(s1[-1])
version = "3.15.3"
print(language + version)

s2 = "Python"

#Slicing of list

l1 = [3,8,1,0,4,9,7,3,6]
print(l1[1:6:1])
print(l1[2:7:2])

# Conectination of lists
l1 = [1,7,2]
l2 = [0,5]
print(l1 + l2)
print(l2 + l1)

s1 = ["Harshit"]
s2 = ["Singh"]
print(s1 + s2)
print(s2 + s1)
fullname = " ".join(s1 + s2)
print(fullname)

#Repetaion of list
l1 = [1,7,2]
l2 = [0,5]
print(l2 * 3)

#Append()
#Add on item in the end of the list
fruits = ["Mango","Orange","Apple"]
print(fruits)
# Syntex : list.append(item)
fruits.append("Cherry")
print(fruits)

#insert
#adds an element before the specified index
# Syntex :  list.insert(index,object)
fruits.insert(2, "Banana")
print(fruits)

#Extend()
fruits = ["Apple", "Orange","Mango"]
fruits.append("Banana")
print(fruits)
fruits.extend(["Cherry","Nuts","Coconut"])
print(fruits)
print(len(fruits))

#Remove()
fruits = ["Apple","Mango", "Orange","Mango"]
fruits.remove("Mango")
print(fruits)

#POP()
fruits = ["Apple","Mango", "Orange","Mango"]
fruits.pop(2)
print(fruits)
