#중첩 for문
""" for dan in range(2, 5):
    print(dan, "단")
    for num in range(1, 10):
        print(f"{dan} x {num} = {dan * num}") """

""" 
#1
floor = int(input("몇 층 찍으실건가요?"))
for i in range(1):
    print(f"{floor}층 기본 별찍기")
    for i in range(floor+1):
        print(i*"*")

#2
for i in range(1):
    print(f"{floor}층 거꾸로 별찍기")
    for i in range(floor,0,-1):
        print(i*"*")

#3
for i in range(1):
    print(f"{floor}층 대칭 별찍기")
    for i in range(floor+1):
        print((floor-i)*" " + (2*i-1)*"*") """


floor = int(input("몇 층 찍으실건가요?"))
#1
for i in range(floor+1): #층 찍기
    for j in range(floor+1):
        if i == j:
            print('*'*(j))
#2
for i in range(floor+1):
    for j in range(floor+1):
        if i == j:
            print(' '*(j)+'*'*(floor-j))
#3
for i in range(floor):
    for j in range(floor):
        if i == j:
            print(" "*(floor-j) + '*'*(2*j+1))