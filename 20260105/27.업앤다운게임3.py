import random
import sys

score_list = []
rank_list = []

while True:
    start = int(input("1) 게임 시작 2) 랭킹 보기 3) 도움말 4) 관리자 모드 5) 게임 종료 >> "))
    #1번 게임시작

#힌트추가중 - 답을 맞춰도 힌트가 나오는 상황
    if start == 1:
        while True:
            easy = input("난이도 선택 a. 쉬움 1- 50 b. 보통 1 - 100 c. 어려움 1- 500 >> ")
            #난이도 쉬움
            if easy == "a":
                answer = random.randint(1,50)
                hint1 = ""
                if answer % 2 == 1:
                    hint1 = "답은 홀수입니다."
                else:
                    hint1 = "답은 짝수입니다."
                print(answer)

                num = int(input("게임시작. 1부터 50까지 중 한 가지 숫자를 입력하세요. >> "))
                t = 0

                while True:
                    if num > answer:
                        num = int(input("DOWN! 더 낮은 숫자를 입력하세요. >> "))                      
                    elif num < answer:
                        num = int(input("UP! 더 높은 숫자를 입력하세요. >> "))
                    elif num == answer:
                        print(f"축하드립니다! {t + 1}번만에 성공하셨습니다! 정답은 {answer}입니다.")
                        score = t + 1
                        new_score = 10000 + score
                        user_name = input(f"플레이어 이름을 입력해주세요: ")

                        #score값 저장
                        score_list.append(score)

                        #이름-시도횟수 출력
                        print("등록되었습니다",user_name, score, "회")

                        rank = str(new_score) + user_name #rank 리스트 만들기(점수+이름)
                        rank_list.append(rank) #rank_list에 값 넣기
                        rank_list.sort(reverse = False) #rank_list 오름차순정렬  

                        cut_rank = []
                        for i in range(len(rank_list)):
                            r = (rank_list[i])
                            cut_rank.append(r[5:])
                    
                        #다시 도전
                        while True:
                            retry = input("다시 도전하시겠습니까? y/n >> ")
                            if retry == "y":
                                break
                            elif retry == "n":
                                print("메뉴로 돌아갑니다.")
                                break
                            else:
                                print("")
                        break
                    t += 1
                    if t == 3:
                        hint = input("힌트가 필요하신가요? y/n >> ")
                        if hint == "y":
                            print(hint1)
                    
                if retry == "n":
                    break
            #난이도 보통
            elif easy == "b":
                answer = random.randint(1,100)
                print(answer)
                num = int(input("게임시작. 1부터 100까지 중 한 가지 숫자를 입력하세요 >> "))
                t = 0
                while True:
                    if t == 3:
                        hint = input("힌트가 필요하신가요? y/n >> ")
                        if hint == "y":
                            print(hint1)
                    if num > answer:
                        num = int(input("DOWN! 더 낮은 숫자를 입력하세요. >> "))
                    elif num < answer:
                        num = int(input("UP! 더 높은 숫자를 입력하세요.>> "))
                    elif num == answer:
                        print(f"축하드립니다! {t + 1}번만에 성공하셨습니다! 정답은 {answer}입니다.")
                        score = t + 1
                        new_score = 10000 + score
                        user_name = input(f"플레이어 이름을 입력해주세요 >> ")

                        #score값 저장
                        score_list.append(score)

                        #이름-시도횟수 출력
                        print(user_name, score, "회")

                        rank = str(new_score) + user_name #rank 리스트 만들기(점수+이름)
                        rank_list.append(rank) #rank_list에 값 넣기
                        rank_list.sort(reverse = False) #rank_list 오름차순정렬  

                        cut_rank = []

                        for i in range(len(rank_list)):
                            r = (rank_list[i])
                            cut_rank.append(r[5:])

                        #다시 도전
                        while True:
                            retry = input("다시 도전하시겠습니까? y/n >> ")
                            if retry == "y":
                                break
                            elif retry == "n":
                                print("메뉴로 돌아갑니다.")
                                break
                            else:
                                print("")
                        break
                    t += 1
                if retry == "n":
                    break

                #난이도 어려움
            elif easy == "c":
                answer = random.randint(1,500)
                print(answer)
                num = int(input("게임시작. 1부터 500까지 중 한 가지 숫자를 입력하세요 >> "))
                t = 0
                while True:
                    if t == 3:
                        hint = input("힌트가 필요하신가요? y/n >> ")
                        if hint == "y":
                            print(hint1)
                    if num > answer:
                        num = int(input("DOWN! 더 낮은 숫자를 입력하세요. >> "))
                    elif num < answer:
                        num = int(input("UP! 더 높은 숫자를 입력하세요 >> "))
                    elif num == answer:
                        print(f"축하드립니다! {t + 1}번만에 성공하셨습니다! 정답은 {answer}입니다.")
                        score = t + 1
                        new_score = 10000 + score
                        user_name = input(f"플레이어 이름을 입력해주세요 >> ")

                        #score값 저장
                        score_list.append(score)

                        #이름-시도횟수 출력
                        print(user_name, score, "회")

                        rank = str(new_score) + user_name #rank 리스트 만들기(점수+이름)
                        rank_list.append(rank) #rank_list에 값 넣기
                        rank_list.sort(reverse = False) #rank_list 오름차순정렬  

                        cut_rank = []

                        for i in range(len(rank_list)):
                            r = (rank_list[i])
                            cut_rank.append(r[5:])

                        #다시 도전
                        while True:
                            retry = input("다시 도전하시겠습니까? y/n >>")
                            if retry == "y":
                                break
                            elif retry == "n":
                                print("메뉴로 돌아갑니다.")
                                break
                            else:
                                print("")
                        break
                    t += 1
                if retry == "n":
                    break

            #난이도 설정 실패
            else:
                print("잘못된 값을 입력하셨습니다. 다시 선택해주세요.")                             
    #2번 랭킹보기
    elif start == 2:
        print("~ 명예의 전당 ~")
        if len(rank_list) < 5:
            for j in range(len(rank_list)):
                print(f"{j+1}위 {cut_rank[j]} {score_list[j]}회")        
        elif len(rank_list) >= 5:
            for j in range(5):
                print(f"{j+1}위 {cut_rank[j]} {score_list[j]}회")
    #3번 도움말            
    elif start == 3:
        help = input("무엇을 도와드릴까요? 아직 기능이 없습니다. 뒤로가기: q >> ")
        while True:
            if help == "q":
                break
            else:
                break

    #4번 관리자모드    
    elif start == 4:
        print("관리자 모드에 접속하셨습니다.")
        setting = int(input("1) 랭킹 초기화하기 2) 최근 기록 확인하기 >> "))
        #랭킹 초기화
        while True:
            if setting ==  1:
                check = input("정말 초기화 하시겠습니까? ㅜ.ㅜ y/n >> ")
                if check == "y":
                    #초기화시키기
                    rank_list.clear()
                    score_list.clear()
                    print("초기화되었습니다!")
                    break
                elif check == "n":
                    #나가기
                    print("실행 취소 >.<")
                    break
            elif setting == 2:
                print("최근 기록")
                #최근 기록 5개 표시하기
                last = len(rank_list)
                if last < 5:
                    for k in range(last):
                        print(f"{cut_rank[k]} {score_list[k]}회")
                    break
                elif last >= 5:
                    for k in range(5):
                        print(f"{cut_rank[last-k-1]} {score_list[last-k-1]}회")
                    break
    #5번 게임종료
    elif start == 5:
        print("게임 종료")
        sys.exit()
