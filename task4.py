
a = 2
b = 2
c = 5

print("a address :", id(a))
print("b address :", id(b))
print("c address :", id(c))

print()

if a is b:
    print("a and b are same objects")

if a is not c:
    print("a and c are different objects")