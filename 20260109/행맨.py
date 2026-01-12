import random
import os

#파일만들기
filename = "ranking_hangman.txt"

# 1) 파일 없으면 생성
if not os.path.exists(filename):
    f = open(filename, "w", encoding="utf-8")
    f.close()

ranking = []
recent_list = []
idea_list = []

# 2) 파일에서 랭킹 불러오기 -> [[tries, name], [tries, name], ...]
ranking = []

f = open(filename, "r", encoding="utf-8")
lines = f.readlines()
f.close()

for line in lines:
    line = line.strip()  # 줄 끝 개행 제거
    if line == "":
        continue

    parts = line.split(",")   # ["3", "철수"]
    if len(parts) != 2:
        continue

    tries_str = parts[0].strip()
    name = parts[1].strip()

    # tries가 숫자인지 간단히 확인
    if tries_str.isdigit():
        tries = int(tries_str)
        ranking.append([tries, name])

#게임시작
def main():
    while True:
        try:
            print()
            print("┌──────────────────────────────┐")
            print("│           행맨 게임          │")
            print("├──────────────────────────────┤")
            print("│    1) 게임시작   2) 랭킹확인 │")
            print("│    3) 도움말     4) 관리자   │")
            print("│    5) 게임종료               │")
            print("└──────────────────────────────┘")
            
            main_menu = int(input("선택 >> "))

            if main_menu == 1:
                game()
                
            elif main_menu == 2:
                if len(ranking) == 0:
                    print("\n아직 랭킹 기록이 없습니다.\n")
                else:
                    print("\n=== 명예의 전당 ===")
                    for i, r in enumerate(ranking):
                        # 5등까지만 보여주기
                        if i >= 5: break
                        print(f"{i+1}등: {r[1]}님 ({r[0]}회 시도)")
                    print("==================\n")
                    
            elif main_menu == 3:
                # 도움말 함수 호출 (규칙 보기 + 의견 남기기)
                help_menu()
                        
            elif main_menu == 4:
                # 관리자 모드 호출
                admin()
                
            elif main_menu == 5:
                print("게임을 종료합니다. 안녕히가세요!")
                break 
                
        except ValueError:
            print("숫자를 입력해주세요.")
#게임 시작
def game():
    print("아래 카테고리 중 하나를 선택해주세요.")
    try:
        input_category = int(input("1) 과일 2) 동물\n입력 >> "))
    except ValueError:
        print("1, 2 중에 입력해주세요.")
        return
    if input_category == 1:
        difficulty_fruit()
    elif input_category == 2:
        difficulty_animal()
    else:
        print()

#과일 난이도 설정
def difficulty_fruit():
    fruit = ["apple","banana","kiwi","avocado"]
    easy_fruit = []
    hard_fruit = []
    
    for i in range(len(fruit)):
        if len(fruit[i]) <= 5:
            easy_fruit.append(fruit[i])
        else:
            hard_fruit.append(fruit[i])

    diff = input("1) easy, 2) hard 중에 한가지를 입력해주세요.\n입력 >> ")
    
    if diff == "1":
            answer = random.choice(easy_fruit)
            print(f"(정답 미리보기: {answer})")
            play(answer) # 정답을 가지고 play 함수로 이동
    elif diff == "2":
        answer = random.choice(hard_fruit)
        print(f"(정답 미리보기: {answer})") 
        play(answer)
    else:
        print()

#동물 난이도 설정
def difficulty_animal():
    animal = ["cat","dog","hamster"]
    easy_animal = []
    hard_animal = []

    for i in range(len(animal)):
        if len(animal[i]) <= 5:
            easy_animal.append(animal[i])
        else:
            hard_animal.append(animal[i])

    diff = input("1) easy, 2) hard 중에 한가지를 입력해주세요.\n입력 >> ")

    if diff == "1":
            answer = random.choice(easy_animal)
            print(f"(정답 미리보기: {answer})")
            play(answer) # 정답을 가지고 play 함수로 이동
    elif diff == "2":
        answer = random.choice(hard_animal)
        print(f"(정답 미리보기: {answer})") 
        play(answer)
    else:
        print()

#게임 내용
def play(answer):
    long = len(answer)
    box = []
    for i in range(len(answer)):
        box.append(answer[i])

    result = []
    for j in range(long):
        result.append("_")

    print(long*"_ ")
    print()
    life = 5
    tries = 0
    global recent_list
    while True:
        print(f"남은목숨: {life}개")
        if "_" not in result:
            print(f"\n축하합니다! 정답은 {answer}입니다!")
            print(f"총 {tries}번 만에 맞추셨습니다!")
            recent_list.append(f"[성공] 정답: {answer}, 시도: {tries}회")
            save_ranking(tries)

            if ask_retry() == True:
                game()
            return
            
        if life <= 0:
            print("당신의 놀라운 추리력 덕분에 행맨이 사망했습니다.")
            print(f"정답은 {answer}이었습니다.")
            recent_list.append(f"[실패] 정답: {answer}, 남은목숨: 0")
            if ask_retry() == True:
                game()
            return

        input_word = input("알파벳을 입력해주세요.\n입력 >> ")

        tries += 1
        
        if input_word in box:
            print(f"{input_word}는 있는 알파벳입니다!\n")

            for k in range(len(answer)):
                if answer[k] == input_word:
                    result[k] = input_word
            
            for l in result:
                print(l, end=" ")
            print("\n") 
        else:
            print(f"{input_word}는 없는 알파벳입니다!")
            for l in result:
                print(l, end=" ")
            print("\n")

#재시도
def ask_retry():
    while True:
        #재시도 입력문구
        retry1 = input("다시 도전하시겠습니까? y/n >> ").strip().lower()
        #재시도 확인
        if retry1 == "y":
            return True
        #재시도 취소
        elif retry1 == "n":
            print("메뉴로 돌아갑니다.")
            print()
            return False
        #다른 값 입력시 다시 while
        else:
            print("y 또는 n을 입력해주세요.")

#랭킹확인
def save_ranking(tries):
    name = input(f"축하합니다! {tries}번 만에 성공하셨습니다.\n명예의 전당에 등록할 이름을 입력해주세요: ").strip()
    
    ranking.append([tries, name])
    ranking.sort()

    f = open(filename, "w", encoding="utf-8")
    for data in ranking:
        # data[0]: tries, data[1]: name
        f.write(f"{data[0]},{data[1]}\n")
    f.close()
    
    print("랭킹 등록이 완료되었습니다!")
    print()

#도움말
def help_menu():
    while True:
        try:
            sel = int(input("\n1) 게임 규칙 보기  2) 개발자에게 의견 남기기  3) 뒤로가기\n입력 >> "))
            if sel == 1:
                print("\n[게임 규칙]")
                print("1. 단어의 길이만큼 밑줄이 주어집니다.")
                print("2. 알파벳 하나를 입력해 단어를 맞춰보세요.")
                print("3. 틀리면 목숨이 줄어듭니다 (총 5개).")
                print("4. 모든 글자를 맞추면 승리!\n")
            elif sel == 2:
                idea = input("의견을 자유롭게 남겨주세요: ").strip()
                idea_list.append(idea)
                print("소중한 의견 감사합니다!\n")
            elif sel == 3:
                break
        except ValueError:
            print("숫자를 입력해주세요.")

#관리자모드
def admin():
    print("\n=== 관리자 모드 접속 ===")
    while True:
        try:
            print("\n1) 랭킹 초기화  2) 최근 플레이 기록  3) 접수된 의견 확인  4) 뒤로가기")
            setting = int(input("입력 >> "))
            
            # 1. 랭킹 초기화
            if setting == 1:
                check = input("정말 랭킹을 초기화 하시겠습니까? (y/n) >> ").lower()
                if check == 'y':
                    ranking.clear() # 리스트 비우기
                    f = open(filename, "w", encoding="utf-8") # 파일 내용 지우기
                    f.close()
                    print("랭킹이 초기화되었습니다.")
                else:
                    print("취소되었습니다.")
            
            # 2. 최근 기록 확인
            elif setting == 2:
                print("\n== 최근 플레이 기록 (최신 10개) ==")
                count = len(recent_list)
                if count == 0:
                    print("플레이 기록이 없습니다.")
                else:
                    # 뒤에서부터 10개까지만 출력
                    for i in range(min(count, 10)):
                        print(recent_list[-(i+1)]) # 역순 출력
            
            # 3. 의견 확인
            elif setting == 3:
                print("\n== 접수된 의견 목록 ==")
                if len(idea_list) == 0:
                    print("아직 접수된 의견이 없습니다.")
                else:
                    for i, idea in enumerate(idea_list):
                        print(f"{i+1}. {idea}")
            
            # 4. 뒤로가기
            elif setting == 4:
                print("관리자 모드를 종료합니다.")
                break
                
        except ValueError:
            print("숫자를 입력해주세요.")
        

#게임 실행
main()