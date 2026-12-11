#Tuple
#Tuple are used in () brakects.
#List are used in [] brackets..

t1 = (1, 2, 3, 4, 5)
print(t1)
t2 = ("Rajesh","Manisha","Rahul","Harshit")
print(t2)

day = ("Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday")
print(day)
print(day[0])
print(tuple(reversed(day)))

num = (1, 2, 3, 4, 5, 6, 7, 8, 9)
print(num[0:5])

t3 = (1,2,3,4,5, True, False, "Rajesh", "Manisha", "Rahul", "Harshit", [1,2,3], {10,20})
print(t3)
print(t3[0])
print(t3[-2])

l1 = (1,2,3,4,5,6,7,8,9)
print(l1, type(l1))

fruits = ("Apple", "Banana", "Mango", "Grapes")
print(fruits, type(fruits))

fruits = list(fruits)
print(fruits, type(fruits))