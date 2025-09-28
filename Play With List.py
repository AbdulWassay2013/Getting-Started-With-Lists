l = [1,5,8,9,2,2,2]
print("original List", l)
c = 0
for i in l:
    c += i
print("Sum =",c)
print("Number of Elements In The List ", len(l))
avg = c / len(l)
print("Average =", avg)
print(l.count(2))
l.sort()
print("Smallest Element of", l[0])
print("Largest Element of", l[-1])