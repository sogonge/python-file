import random
memory = []

while True:
    x = int(input("1) 추첨 2) 이력 보기 3) 종료 : "))
    if x == 1:
        print("~추첨 시작~")
        a = random.randint(1,45)
        lotto = []
        lotto.append(a)
        count = len(lotto)
        while True:
            if count < 6:
                a = random.randint(1,45)
                if a not in lotto:
                    lotto.append(a)
                    count += 1
            elif count == 6:
                lotto.sort(reverse = False)
                memory.append(lotto)
                print("추첨 로또번호: ", end = "")
                for i in range(6):
                    print(lotto[i], end = " ")
                print()
                break
    elif x == 2:
        print("추첨된 이력")
        for j in range(len(memory)):
            print(f"{j+1}회차 추첨 로또번호: {memory[j][0]} {memory[j][1]} {memory[j][2]} {memory[j][3]} {memory[j][4]} {memory[j][5]}")
    elif x == 3:
        print("종료")
        break
    else:
        print("잘못된 값을 입력하여 돌아갑니다.")
