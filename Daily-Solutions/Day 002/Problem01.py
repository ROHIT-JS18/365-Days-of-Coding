'''
While working with Python tuples, 
we can have a problem in which we need to perform concatenation of records from the similarity of initial element. 
This problem can have applications in data domains such as Data Science.

For eg.
Input  : test_list = [(5, 6), (5, 7), (5, 8), (6, 10), (7, 13)] 
Output : [(5, 6, 7, 8), (6, 10), (7, 13)] 
'''
test_list = [(5, 6), (5, 7), (5, 8), (6, 10), (7, 13)] 
new = []

for tup in test_list:
    if new and new[-1][0] == tup[0]:
        new[-1] = new[-1]+tup[1:]
    else:
        new.append(tup)

print(new)
