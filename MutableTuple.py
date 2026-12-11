#Mutability & Imutability
# Lists are mutable, meaning you can change their content without changing their identity. Tuples are immutable, meaning once they are created, their content cannot be changed.
#Tuples are immutable, meaning once they are created, their content cannot be changed. Lists are mutable, meaning you can change their content without changing their identity.

s1 = "We are learning Python, Python is fun."
s2 = s1.replace("Python", "Java")
print(s1)
print(s2)   

t1 = ("Mango", "Banana", "Apple")
print(id(t1))
t1.append("Grapes")  # This will raise an AttributeError since tuples do not have an append method  
print(t1)
print(id(t1))
