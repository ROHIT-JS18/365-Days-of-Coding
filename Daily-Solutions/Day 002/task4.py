# Count no of tuples, list and set from a list

# list1 = [{'hi', 'bye'},{'Geeks', 'forGeeks'},('a', 'b'),['hi', 'bye'],['a', 'b']]

# Output:

# List-2
# Set-2
# Tuples-1

list = 0
set = 0
tuples =  0
mixed = 0
list1 = [{'hi', 'bye'},{'Geeks', 'forGeeks'},('a', 'b'),['hi', 'bye'],['a', 'b']]
for i in list1 :
    if type(i).__name__  == 'set' :
        set += 1
    elif type(i).__name__  == 'list' :
        list +=1
    elif type(i).__name__  == 'tuple' :
        tuples += 1
    elif type(i).__name__  == 'dict' :
            dict += 1
    else:
        mixed  += 1

print(set,list,tuples,mixed)
         
