import random
import os

filename = "ranking.txt"

# 1) 파일 없으면 생성
if not os.path.exists(filename):
    f = open(filename, "w", encoding="utf-8") #파일이 없다면 오픈, 쓰기, utf-8
    f.close() #파일 닫기

# 2) 파일에서 랭킹 불러오기 -> [[tries, name], [tries, name], ...]
ranking = [] 

f = open(filename, "r", encoding="utf-8") #filename이란 파일을 열고, 읽기
lines = f.readlines() #한 줄씩 lines에 넣겠다
f.close() #닫기

for line in lines: #시도횟수, 이름\n
    line = line.strip()  # 줄 끝 개행 제거 [시도횟수, 이름\n] \n을 없애줌
    if line == "":
        continue  #저장하지 않고 넘어가기

    parts = line.split(",")   # ["3", "철수"]
    if len(parts) != 2: #데이터가 두개 들어오면 (3, 철수)
        continue #아니면 아래로 넘어가지 말고 다시 돌아가달라

    tries_str = parts[0].strip() #공백제거하고 할당하기
    name = parts[1].strip()

    # tries가 숫자인지 간단히 확인
    if tries_str.isdigit():
        tries = int(tries_str)
        ranking.append([tries, name]) #ranking에 추가

# 3) 기존 TOP5 출력
ranking.sort()  # tries(시도횟수) 기준 오름차순 정렬 (리스트 첫 값 기준)
print("\n===== 기존 랭킹 TOP 5 =====")
if len(ranking) == 0:
    print("아직 랭킹 기록이 없습니다.")
else: #랭킹있으면
    top = ranking[:5]
    for i in range(len(top)): #랭킹 갯수만큼 반복문 돌리기
        print(f"{i+1}위) {top[i][1]} - {top[i][0]}회")
print("==========================\n")


# -------------------
# 4) 업앤다운 게임 시작
# -------------------
answer = random.randint(1, 2)
tries = 0

print("업앤다운 게임 시작! (1~100)")
while True:
    guess = input("숫자 입력: ")

    if guess.isdigit() == False:
        print("숫자만 입력해 주세요.")
        continue #숫자입력안되면 다시 #continue는 while을 나가는게 아님

    guess = int(guess)
    tries += 1

    if guess < answer:
        print("UP")
    elif guess > answer:
        print("DOWN")
    else:
        print(f"정답! {tries}번 만에 맞췄습니다.")
        break

# 5) 닉네임 입력 받고 랭킹에 추가
name = input("닉네임을 입력하세요: ").strip()
if name == "":
    name = "익명" #값 입력안됐을 때

ranking.append([tries, name])

# 6) txt 파일에도 즉시 저장(한 줄 추가)
f = open(filename, "a", encoding="utf-8") #a는 append 추가하겠다는 뜻
f.write(f"{tries},{name}\n") #이스케이프 문자/함수 \n (줄바꿈)
f.close()

# 7) 정렬 후 TOP5 출력
ranking.sort()

print("\n===== 최신 랭킹 TOP 5 =====")
top = ranking[:5]
for i in range(len(top)):
    print(f"{i+1}위) {top[i][1]} - {top[i][0]}회")
print("==========================")