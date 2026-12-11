name = "Harshit"
age = 7
language ="Python"
hours = 3
print(name, "is", age, "Years old. ")
print(name,"is",age,"Years old.", "He studies",language,hours,"hours a day")

#using fstring
print(f"{name} is {age} years old. He studies {language} {hours} hours a day.")

sub1 = 78
sub2 = 87
sub3 = 83
#Harshit score
print(f"{name} scored {sub1 + sub2 + sub3} marks in total")
percent = (sub1 + sub2 + sub3)/3
print(f"{name} got {percent}%")