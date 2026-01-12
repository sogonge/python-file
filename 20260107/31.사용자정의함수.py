#사용자 정의 함수 def
def show_students():
    print("학생 목록 출력")
    print("kim - 90점")
    print("lee - 80점")

show_students() #한줄로 그대로 불러올 수 있다.

#조건
#1. 2번 이상 반복이 된다.
#2. while / if 구조 자체가 반복이 된다.
#3. 한 함수가 입력/처리/출력 -> 나누기
#4. 한번 고치면 여러 곳을 고쳐야한다.
""" 
def 함수이름(매개변수): #함수이름이란걸 만들거다.
    실행할 코드 작성 """

def add(a, b):      #a, b는 매개변수
    return a + b    #연산을 하고, 가지고 있음. -> 필요에 의해 반환(돌려준다)
print(add(3, 4))    #3,4는 인자(인수)
print(add(2, 20))

def add(a, b = "안녕하세요"):
    print(b, a)
add("이소현님")

#가변인자
def total(*args):
    print(args)
total(1,2,3,4) #print가 def안에 있으면 안써도됨 #튜플형태로 반환함 - 불변

def sum_all(*nums):
    total = 0
    for n in nums:
        total += n
    return total
print(sum_all(1,2,3,4,5))

#가변 딕셔너리
def show_info(**kwargs):
    print(kwargs)

def show_info(**info):
    for k, v in info.items():
        print(k, ":", v)
show_info(name = "kim", score = [80,90], grade = "c")

def example(a, *args, **kwargs):
    print(a)
    print(args)
    print(kwargs)
example(1,2,3,4,name="이소현") #a는 맨 앞 하나만 출력, 나머지는 가변인자로 받기, 키와 값으로 적은건 딕셔너리f

#업앤다운 -> 로또번호 -> 가위바위보
#업앤다운 - 게임만 def로 묶기 def game():

#전역변수 / 지역변수

""" def game():#먼저 선언해주기 import처럼
    n = 0 #지역변수
    return n #이렇게 새로 받아야 def를 나오고 나서도 n이 유지

c = 0 #전역변수
n = 0 #전역변수

game(c, n)
    game(a, b) """

#ex)
x = 10 #전역변수
def func():
    y = 5
    print(x) #지역변수
    print(y)
    return y
func() #print(x, y)일때 y가 안나옴 y를 받으려면 def 안에 return y 적어야함
""" print(x, y) """

#Error
""" x = 10
def func1():
    x = x + 1
    return x #-> 안됨
func1() """
#실행 가능
x = 10
def func1(): #연산만 할 수 있도록
    return x + 1 #-> 안됨
func1()
#immutable(변경할 수 없는) vs mutable(변경할 수 있는)
#immutable: 숫자, 문자, 튜플
#mutable: 리스트, 딕셔너리, 셋

data1 = {"x":10}
def func3(s):
    s["x"] += 1
func3(data1)
print(data1) #원본 수정 출력 -> 원본 유지하고 싶으면?

data2 = {"x":10}
def func4(s):
    data3 = s.copy() #얕은 복사, 복사해서 할당해서
    data3["x"] += 1
    return data3 #새로운 변수에 담기
new_data = func4(data2)
print(data2)    #원본
print(new_data) #수정본