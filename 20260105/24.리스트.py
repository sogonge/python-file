""" #자료구조 - 리스트/튜플/딕셔너리/셋
nums = [1,2,3] #리스트: 순서가 있고, 값을 바꿀 수 있다.
num = (1,2,3) #튜플: 순서가 있지만, 값을 바꿀 수는 없다.
person = {"name1":"김병철","name2":"이소현"} #딕셔너리: 이름:값(키:값) - 사물함
u = {1,2,3} #셋: 중복을 허용하지 않는 구조

#리스트
nums = [1,2,3]
print(nums)

#2라는 값을 꺼내고 싶을 때
print(nums[1]) #인덱스 번호 - 자리의 주소를 말하는 것!

#값을 변경하고 싶을 때
nums[2] = 25
print(nums)
print(nums*3)

#여러 리스트를 병합
nums2 = [34,23,78]
print(nums+nums2)

#구조 변경 - 리스트 반복문
for n in nums2: #안에 있는 갯수만큼 n에 넣기
    print(n*3) #n의 값들에 3씩 곱해져서 나옴

for n in range(len(nums2)): #len을 이용해서 nums2 안에 들어있는 갯수만큼 출력해달라고 하기 #그냥은 정수가 아니라 안됨
    print(n*4) """

#리스트 슬라이싱
nums = [10, 20, 30, 40]
print(nums[1:4]) #range랑 똑같음
print(nums[:4]) #start를 지워도 실행됨
print(nums[2:]) #end을 지워도 실행됨
print(nums[::2]) #마지막은 step
print(nums[::-1])

scores = [70, 75, 65, 43, 14]
r_scores = scores[-3:]
print(r_scores) #최근 점수를 받겠다.

#리스트 메서드 - 도구, 방법
#리스트.메서드()의 형태
nums = [] #빈 리스트 입력
#nums = 0
nums.append(12)
nums.append("이소현") #넣고싶은 값 추가하기
nums.append([10, 20]) #10, 20 추가
print(nums)
#2차원 리스트 [12, '이소현', [10, 20]]
print(nums[2][1]) # [10,20]중에서 인덱스 1번 호출, 호출된 값은 정수로 인식됨!
nums.insert(0, 20) #0번째에 20이라는 숫자를 넣어라.
print(nums)
nums.extend([10,20]) #뒤에 이어붙여라.
print(nums)
nums.extend(["이소현"])
print(nums)

for s in scores:
    if s >= 75:
        nums.append(s)
print(nums)

""" #삭제
nums.remove(20) #지정 값 삭제
print(nums)
#삭제2 - pop():인덱스로 삭제 및 반환
last = nums.pop(2) #[10, 20]를 삭제
print(last)
print(nums)
#삭제3
del nums[0] #몇번째 값을 지우겠다. 재사용불가
print(nums)
#삭제4 - 초기화
nums.clear()
print(nums) """

#리스트 길이 확인 - len
print(len(nums)) #정수로 반환됨
#개수(탐색) - count
print(nums.count(12)) #12가 몇 개 있는지?
#위치 찾기(탐색) - index
print(nums.index(12)) #12라는 값의 위치가 어디냐?

#순서 정렬 - sort()
nums = [30, 10, 20]
#nums.sort(reverse = True) #기본은 오름차순, False 오름차순/True 내림차순

#뒤집기 - reverse() 값의 앞뒤 뒤집기
nums.reverse() #뒤집기
print(nums)
