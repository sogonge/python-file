import random

score_list = []
rank_list = []
recent_list = []

#입력/출력/게임/메뉴

#업앤다운 게임시작 - 번호선택
def main():
    while True:
        start = int(input("1) 게임 시작 2) 랭킹 보기 3) 도움말 4) 관리자 모드 5) 게임 종료 >> "))
        #1번 게임시작
        if start == 1:
            select_mode()
        #2번 랭킹보기
        elif start == 2:
            ranking()
        #3번 도움말
        elif start == 3:
            help(idea_list)
        #4번 관리자모드    
        elif start == 4:
            admin(idea_list)
        #5번 게임종료
        elif start == 5:
            print("게임 종료")
            break

#1-1 난이도 선택
def select_mode():
    while True:
            m = {"a":50, "b":100, "c":500}
            mode = input("난이도 선택 a. 쉬움 1- 50 b. 보통 1 - 100 c. 어려움 1- 500 >> ")
            
            if mode in m:
                limit = m[mode]
                answer = random.randint(1, limit)
                print(answer)
                #게임 진행
                t = play(answer)  
                #점수 저장
                save_score(t)
                #재시도
                if ask_retry() == True:
                    break
                else:
                    return
            else:
                print("")
#1-1-1 게임 진행
def play(answer):
    t = 0
    while True:
        num = int(input("숫자 입력 >> "))
        t += 1

        if num > answer:
            print("DOWN! 더 낮은 숫자를 입력하세요.")                
        elif num < answer:
            print("UP! 더 높은 숫자를 입력하세요.")
        elif num == answer:
            print(f"축하드립니다! {t}번만에 성공하셨습니다! 정답은 {answer}입니다.")
            return t

#1-1-2 점수저장
def save_score(t):
    score = t
    new_score = 10000 + score
    user_name = input("플레이어 이름을 입력해주세요: ")

    #전역 리스트에 score값 저장
    score_list.append(score)
    print("등록되었습니다", user_name, score, "회")

    rank = str(new_score) + user_name #rank 리스트 만들기(점수+이름)
    recent_list.append(rank) #그대로의 값
    rank_list.append(rank) #rank_list에 값 넣기
    rank_list.sort(reverse = False) #rank_list (10001이소현 형태)오름차순정렬 

#1-1-3 재시도
def ask_retry():
    while True:
        retry1 = input("다시 도전하시겠습니까? y/n >> ")
        if retry1 == "y":
            return True
        elif retry1 == "n":
            print("메뉴로 돌아갑니다.")
            return False
        else:
            print("")

#2번 랭킹보기
def ranking():
    print("== 명예의 전당 ==")
    count = len(rank_list)
    if count > 5:
        count = 5
    for j in range(count):
        data = rank_list[j]
        r_score = int(data[:5]) - 10000
        r_name = data[5:]
        print(f"{j+1}위 {r_name}님 {r_score}회")

#3번 도움말
idea_list = []
def help(idea_list):
    h = input("무엇을 도와드릴까요? 1) 게임설명 2) 의견남기기 3) 뒤로가기 >> ")
    while True:
        if h == "1":
            print("Up Down을 통해 랜덤한 숫자를 맞추는 게임입니다.")
        #의견 남기기
        elif h == "2":
            idea = input("의견을 자유롭게 남겨주세요. >> ")
            idea_list.append(idea)
            print("감사합니다.")
        elif h == "3":
            break
        else:
            break
#4번 관리자모드
def admin(idea_list):
    print("관리자 모드에 접속하셨습니다.")
    while True:
        setting = int(input("1) 랭킹 초기화하기 2) 최근 기록 확인하기 3) 의견 확인하기 4) 뒤로가기 >> "))
        if setting ==  1:
            #랭킹 초기화 
            reset()
        elif setting == 2:
            #최근기록 확인
            recent()
        elif setting == 3:
            #의견 확인
            x = len(idea_list)
            for i in range(x):
                print(f"{i+1}번째 의견: {idea_list[i]}")
        elif setting == 4:
            #뒤로가기
            print("관리자모드를 종료합니다.")
            break
        else:
            print("")
#4-1 랭킹 초기화
def reset():    
    #초기화 확인문구
    check = input("정말 초기화 하시겠습니까? ㅜ.ㅜ y/n >> ")
    if check == "y":
        #초기화시키기
        rank_list.clear()
        score_list.clear()
        print("초기화 완료!")
    elif check == "n":
        #나가기
        print("실행 취소!")
    else:
        print("")
#4-2 최근 기록 확인
def recent():
    print("== 최근 플레이 기록 (최신순) ==")
    #최근 기록 10개 표시하기
    count = len(recent_list)
    count1 = count
    if count == 0:
        print("플레이 기록이 없습니다.")
    if count >= 10:
        count1 = 10

    for j in range(count1):
        data = recent_list[-j-1]
        r_score = int(data[:5]) - 10000
        r_name = data[5:]
        print(f"{r_name}님 {r_score}회")
#실행
main()