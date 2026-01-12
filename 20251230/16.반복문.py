#반복문
""" for 변수 in 반복횟수/범위:
    print() """

#숫자를 반환받는 for문
for i in range(5): #0부터시작 0 1 2 3 4
    print(i)

#문자 자체를 반복하는 for문
for i in range(5): # 0 1 2 3 4
    print("안녕하세요")

#문자+숫자
for i in range(5): # 0 1 2 3 4
    print(f"{i+1}위 입니다.")

for i in range(1,6): #(start, end) 시작은 무조건 나옴 끝은 안나옴. end 바로 전까지 나옴. 6을 만나면 끝
    print(f"{i}위 입니다.")

#300400500
for i in range(3,6):
    print(f"{i*100}",end = "")

#step 주기
for i in range(1,6,2): #(start,end,step)
    print(i)

for i in range(300,600,100):
    print(f"{i}",end="")

#step 사용 3의 배수 100까지
for i in range(1,101,3):
    print(i-1)
#step 사용x if 사용 3의 배수 100까지
for i in range(1,101):
    if i % 3 == 0:
        print(i)