numbers=[1,2,3,4,5,6,7,8,9,10]
for n in numbers:
    sq=n*n
    print(f"Square of {n} is {sq}")
    print("Square of",n,"is",sq)

fruits=["apple","banana","cherry","orange","mango"]
for f in fruits:
    print(f"No.of letters in {f} is {len(f)}")

for i in range(2,101,2):
    print(f"Cube of {i} is {i**3}")

squares=[]
for n in range(1,11):
    sq=n*n
    squares.append(sq)
print(squares)

square=[n**2 for n in range(1,11)]
print(square)

cubes=[]
for n in range(1,11):
    c=n**3
    cubes.append(c)
print(cubes)

cube=[n**3 for n in range(1,11)]
print(cube)