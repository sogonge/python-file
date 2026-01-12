import random

a = random.randint(1,100)

while True:
    start = int(input(f"menu: 게임 시작 - 1, 게임 종료 - 2, 숫자를 입력하세요."))
    if start == 1:
        print("~게임 시작~")
        num = int(input("1부터 100까지 중 숫자 하나를 입력하세요: "))
        t = 0
        while True:
            if num > a:
                num = int(input("더 낮은 숫자를 입력해주세요: "))
            elif num < a:
                num = int(input("더 높은 숫자를 입력해주세요: "))
            else:
                print(f"축하드립니다! {t + 1}번만에 성공하셨습니다! 정답은 {a}입니다.")
                break
            t += 1
    elif start == 2:
        print("~게임 종료~")
    else:
        print("잘못된 값을 입력하셨습니다. 메뉴로 돌아갑니다.")