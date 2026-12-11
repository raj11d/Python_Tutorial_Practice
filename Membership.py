#Membership Operation
#in

s1 = "Python is Fun"
print("Python" in s1)
print("i" in s1)
print("z" in s1)

# not in
s1 = "Python is Fun"
print("Python" not in s1)
print("z" not in s1)
print("java" not in s1)

#comparison of string

print("Python " == "Python")

#Removing spaces free a string - strip()
s1 = "Python         "
s2 = s1.strip()
print(s2)

print(s1.strip() == "Python")

#Replace()

s1 = "We are learning Python"
print(s1)
print(s1.replace("Python", "Java"))