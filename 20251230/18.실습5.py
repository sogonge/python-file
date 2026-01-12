#구구단
#for문 연산을 위해서 작성하고...
#input을 통해서 몇 단 입력할까요?
#출력 - 2 x 1 = 2 의 형태로 2 x 9 = 18까지 나오게

ggd = int(input("몇 단을 입력하시겠습니까?"))
for i in range(1,10):
    print(f"{ggd} x {i} = {ggd*i}")