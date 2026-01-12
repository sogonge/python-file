#while문을 사용해서
#1을 누르면 "게임 시작"
#2를 누르면 "게임 종료"

while True:
    num = int(input("1 - 게임시작 / 2 - 게임종료, 번호를 입력해주세요:"))
    if num == 1:
        print('"게임 시작"')
    elif num == 2:
        print('"게임 종료"')
    else:
        print(input("정확한 번호를 입력해주세요! "))
        break