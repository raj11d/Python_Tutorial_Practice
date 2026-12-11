student_details1 = ("John Doe", 20, "Computer Science")
student_details2 = ("Jane Smith", 22, "Mathematics")
student_details = student_details1 + student_details2
print(student_details)

# * Operator

l1 = ("class 5", 5000)
print(l1 * 3)

#Membership operator, In , Not in

print("John Doe" in student_details1)
print("Jane Smith" not in student_details2)

#count() method

t1 = (1, 2, 3, 4, 5, 1, 2, 1)
print(t1.count(1))

#index() method
print(t1.index(2))

#min(tuple), max(tuple), sum(tuple)
print(min(t1))
print(max(t1))
print(sum(t1))