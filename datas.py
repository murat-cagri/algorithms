# Lists
lists = [1, 2, 3, 4, 5]
print(lists)
lists += [32]
print(lists)
lists.append(34)
print(lists)
del lists[0]
print(lists)
lists.pop(1)
print(lists)

# Dictionaries
d = {'a': 1, 'b': 2}
print(d.get('a'))
d['c'] = 3
print(d)
print(d.values())
print(d.keys())
d.pop('a')
print(d)
d2 = {'c': 22, 'd': 14}
d.update(d2)
print(d)

# Sets
s = (1, 2, 'murat')
s2 = (1, 3, 4)
s3 = s + s2 + (1, 1, 1)
print(s3)
