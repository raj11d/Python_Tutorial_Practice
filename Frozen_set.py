s1 = {1,2,3,4,5}
s1.add(-1)
print(s1)

#Frozen sets are immutable sets, meaning you cannot add or remove elements from a frozen set after it has been created.
fs1 = frozenset({1,2,3,4,5})
print(type(fs1))
print(fs1,type(fs1))
fs2 = frozenset({1,2,3,4,5,6,7,10,20})
print(fs2,type(fs2))
print(fs1 | fs2)  # Union of two frozen sets
