a = [1,2,3,4,5] #this is a list
b = [1,True,3.4,"list can have anything"]

a[4] = 100
result = b[1:3]  # this is slice

print(a)
print(b)
print(a[0])
print(result)

a.append(b)
print(a)

c = (1,2,3,4) #this is tuple
print(c)

#c[2] = 100 #this is wrong tuple can't be change
#print(c)

d = {1,2,3,5,10,4,2,4,5} #this is a set and a set can't have repeating values while printing you can see
print(d)

e = {'a':10,'b':20} #this is dictionary in key:value pair
print(e)