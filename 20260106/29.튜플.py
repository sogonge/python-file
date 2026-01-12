#튜플
# ()
t = (10,20,30) #튜플
print(t)

t2 = 10,20,30 #튜플 소괄호는 쓰지 않아도 같다!
print(type(t2))

t3 = (10,)
print(t[0],t[1],t[2])
#t[0] = 30 #에러 튜플은 수정이 불가! -> 에러나옴 튜플은 전시품느낌

for i in t:
    print(i)

#슬라이싱
print(t[1:])
#튜플 메서드 - 많지 않음
#count() 몇 개?
print(t.count(20))
#index() 어디에 있지
print(t.index(30))

t =(10,20,30)
a, b, c = t
print(a,b,c)
#값 교환
x, y = 1, 2
x, y = y, x
print(x, y)