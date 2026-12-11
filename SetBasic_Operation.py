nums1 = {1,3,2,0,-1}
nums2 = {1,3,2,0,-1,4,5}

# membership operation - in, not in
print(3 in nums1)
print(10 not in nums1)

# conversion of  set
print(nums1 | nums2)  # This will raise a TypeError since sets do not support the + operator

#repeting sets
#print(nums1 * 3)  # This will raise a TypeError since sets do not support the * operator

num = (10,20,30,40,10,30,50,40,50,60)
num = set(num)
print(num)

weekdays = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
weekdays = set(weekdays)
weekdays=list(weekdays)
print(weekdays)

#Are sets mutable or immutable?
# Sets are mutable, meaning you can add or remove elements from a set after it has been

set1 = {10, 20, 30}
set1.add(40)  # Adding an element to the set
set1.remove(20)  # Removing an element from the set
print(set1)

student1 = {"math","hindi","english","math","cs","physics"}
student2 = {"english","biology","chemistry","math","physics"}
print(type(student1))
print(type(student2))

#common subjects in student1 and student2
common_subjects = student1.intersection(student2)
common_diff = student1.difference(student2)
uniion_subjects = student1.union(student2)

print(common_subjects)
print(common_diff)
print(uniion_subjects)

all_subjects = student1 | student2
print(all_subjects)

