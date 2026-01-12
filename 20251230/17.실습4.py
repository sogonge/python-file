#1
floor = int(input("몇 층 찍으실건가요?"))
for i in range(floor+1):
    print(i*"*")
 
#2
for i in range(floor,0,-1):
    print(i*"*")

#3
for i in range(floor+1):
    print((floor-i)*" " + (2*i-1)*"*")

#for문은 무조건 1개만