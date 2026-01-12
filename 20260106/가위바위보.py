import random
import sys

c = ["가위","바위","보"]

while True:
    start = int(input("1) 가위바위보 단일게임 2) 가위바위보 3판 2선승 3) 묵찌빠 4) 게임 종료 >> "))
    #1번 가위바위보
    if start == 1:
        print("가위 바위...")
        while True:
            r = random.choice(c)
            win = 0
            lose = 0
            while True:
                me = input("가위:a 바위:s 보:d >> ")
                if r == "가위":
                    if me == "a":
                        print("나:✌️  상대:✌️")
                        print("비겼습니다.")
                    elif me == "s":
                        print("나:✊  상대:✌️")
                        print("이겼습니다!")
                        print("메뉴로 돌아갑니다.")
                        print("")
                        break
                    elif me == 'd':
                        print("나:✋  상대:✌️")
                        print("졌습니다...")
                        print("메뉴로 돌아갑니다.")
                        print("")
                        break
                elif r == "바위":
                    if me == "a":
                        print("나:✌️  상대:✊")
                        print("졌습니다...")
                        print("메뉴로 돌아갑니다.")
                        print("")
                        break
                    elif me == "s":
                        print("나:✊  상대:✊")
                        print("비겼습니다.")
                    elif me == 'd':
                        print("나:✋  상대:✊")
                        print("이겼습니다!")
                        print("메뉴로 돌아갑니다.")
                        print("")
                        break
                elif r == "보":
                    if me == "a":
                        print("나:✌️  상대:✋")
                        print("이겼습니다!")
                        print("메뉴로 돌아갑니다.")
                        print("")
                        break
                    elif me == "s":
                        print("나:✊  상대:✋")
                        print("졌습니다...")
                        print("메뉴로 돌아갑니다.")
                        print("")
                        break
                    elif me == 'd':
                        print("나:✋  상대:✋")
                        print("비겼습니다.")
            break
    #2번 가위바위보
    elif start == 2:
        print("가위 바위...")
        t = 0
        while True:
            r = random.choice(c)
            win = 0
            lose = 0
            while True:
                me = input("가위:a 바위:s 보:d >> ")
                if r == "가위":
                    if me == "a":
                        print("나:✌️  상대:✌️")
                    elif me == "s":
                        print("나:✊  상대:✌️")
                        win += 1
                    elif me == 'd':
                        print("나:✋  상대:✌️")
                        lose += 1
                elif r == "바위":
                    if me == "a":
                        print("나:✌️  상대:✊")
                        lose += 1
                    elif me == "s":
                        print("나:✊  상대:✊")
                    elif me == 'd':
                        print("나:✋  상대:✊")
                        win += 1
                elif r == "보":
                    if me == "a":
                        print("나:✌️  상대:✋")
                        win += 1
                    elif me == "s":
                        print("나:✊  상대:✋")
                        lose += 1
                    elif me == 'd':
                        print("나:✋  상대:✋")
                t += 1
                
                print(f"나:상대 {win}:{lose} 시도횟수: {t}회")

                if lose == 3:
                    print(f"{lose}:{win}로 패배하셨습니다...")
                    print("메뉴로 돌아갑니다.")
                    print("")
                    break
                elif win == 3:
                    print(f"{win}:{lose}로 승리하셨습니다!")
                    print("메뉴로 돌아갑니다.")
                    print("")
                    break
            break
    elif start == 3:
        print("묵찌빠 아직 안했어요.")

    elif start == 4:
        sys.exit()
