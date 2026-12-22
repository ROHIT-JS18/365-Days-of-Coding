'''
Multiply Adjacent elements (both side) 
and take sum of right 
and lest side multiplication result.

The original tuple : (1, 5, 7, 8, 10)
Resultant tuple after multiplication : 

(1*5, 1*5+5*7, 7*5 + 7*8, 8*7 + 8*10, 10*8) -> (5, 40, 91, 136, 80)

output-(5, 40, 91, 136, 80)
'''

t = (1, 5, 7, 8, 10)
new = []
prev = 0

for i in range(len(t)-1):
    current = t[i] * t[i+1]
    result = prev + current
    new.append(result)
    prev = current

new.append(prev)
print(new)
