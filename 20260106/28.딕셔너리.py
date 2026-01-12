#리스트 1차원 2차원
#딕셔너리
person ={"name1":"홍길동","age":22,"s":[1,2,3]} #이름:값 키:값
print(person)
print(person["name1"])
print(type(person["s"]))
student ={"name":"이소현", "age":"20", "grade":3}
print("이름",student["name"])

person["name1"] = "이소현" #중복불가 같은게 있으면 변경
person["이름"] = "이소현" #다르면 추가
person["age"] = 21
print(person)

#person이라는 딕셔너리 안에 있는것들을 하나씩 출력
for k in person:
    print(k)            #key
    print(person[k])    #value

#여러 학생들의 정보관리
students = [
    {"name":"민수","score":80},
    {"name":"성민","score":60},
    {"name":"은혁","score":70}
]
for s in students: #리스트 반복문
    print(s["name"], s["score"])
total = 0
for s in students: # s = {"name":"은혁","score":70}
    total += s["score"]
print("평균점수:", total/len(students))

student = {"name":"홍길동", "age":"20", "grade":3}
if student["grade"] >= 3:
    student["result"] = "우수학생"
else:
    student["result"] = "보통학생"
print(student)
#keys / values/ items 자주 사용
student = {"name":"홍길동", "age":"20", "grade":3}
print(person.keys()) # : 왼쪽
print(person.values()) # : 오른쪽
print(person.items()) #()묶여서 나옴

for k, v in person.items(): #('name1':,'이소현)
    print(k, v)
#딕셔너리 메서드
#값을 가져오기
print(person.get("age"))
print(person.get("name1"))
#기본값 지정 print(person.get("age","-"))
#값 추가/갱신
print(person.update({"age":21,"city":"seoul"}))
print(person)
#값 삭제1 - 휴지통
a = person.pop("s")
print(a)
print(person)
#해당값을 콕 집어 완전삭제
del person["이름"]
print(person)
#마지막 요소 삭제 - popitem()
k, v = person.popitem() #person이라는 값에 가장 마지막에 추가된 것을 k,v에 담고 삭제
print(k, v)
print(person)
#전체 삭제 clear()
#person.clear()
print(person)
print(len(person)) #정수로 반환
#포함여부 (키 기준) in
print("name1" in person) #person에 name1이 있다면 true 출력
print("age" in person) #참/거짓으로 출력

