print("Hello World")
x="1212345"
print(x.lower())
print(x.upper())
print(x.find("thon"))
print(x.isdigit())
print(len(x))
print(x[-3:-1])
print(x[2:4])
print(x+ " i am here ")
print(x*3)
print(abs(-2.9))
print(8//3)

import math

print(math.ceil(2.2))
print(math.sqrt(64))
x=0
x+=4
print(x)

x=input("x: ")
y = int(x) + 1
print(y)
print(type(x))
print(type(y))

print(10==3)

temp = 15
if temp > 30:
    print("warm")
elif temp < 15:
    print("cold")
else:
    print(f"{temp} not recorded")
print("done")

message="its hot" if temp>30 else "its cold"
print(message)

a = True
b = True
if a or b:
    print(a , b )

age=22

print("eligible") if 18<= age < 65 else print("not eligible")

x="abcdef"
for number in range(1,len(x),2):
    print("test run", number , (number) * ".")
    if number == 7:
        break
else:
    print("without for loop break")

for x in range(3):
    for y in range(2):
        print(f"({x} , {y})")


for x in [1,2,3,4]:
    print(x)

num=100
while num>0:
    num//=2
    print(num)

command=""
while command !='quit':
    command = input(">")
    print("ECHO", command)

while True:
    command = input(">")
    print("ECHO", command)
    if command.lower() == 'quit':
        break

for x in range(1,10):
    if x%2 ==0:
        print(x)

