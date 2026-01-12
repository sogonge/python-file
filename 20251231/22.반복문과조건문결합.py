""" while number <= 10:
    if num % 2 == 0:
        print(num)
    num+=1 """

a = int(input("1부터 10까지 중 마음에 드는 숫자 하나를 입력해주세요."))
for i in range(1,11):
    if i == a:
        print("여기")
    else:
        print("X")

