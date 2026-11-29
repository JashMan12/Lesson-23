chicken=[1,2]
fish=["Apple","Bob"]
Boy=list(zip(chicken,fish))
print(Boy)

for x,y in zip(chicken,fish[::-1]):
    print(x,y)

low=[9,2,1,6]
high=["hi","hello","Hola","Goodmoring"]
Mydict={low:high for low,high in zip(low,high)}
print(Mydict)