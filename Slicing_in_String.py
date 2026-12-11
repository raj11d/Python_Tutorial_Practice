s1 = "Hello World"
print(s1)

#length of the string
print(len(s1))

#indexing
print("First char", s1[0])
print("Last char",s1[-1])

"""
Syntax of indexing: string[index]
Syntax of slicing: string[start:end:stop]
start: starting index at which the slicing operation starts.
end: ending index at which the slicing stops (excluede)
stop: Integer that specifies the stop for the slicing
"""
print(s1[2:7:1])
print(s1[2:9:2])
print(s1[1:12:3])