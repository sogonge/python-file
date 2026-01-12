#형 변환
a = int(input("태어난 연도를 입력하세요 : "))
#b = input("나이를 입력하세요 : ")
c = 2026
#print(a, b)
print(f"제가 태어난 연도는 {a}이구요, 제 나이는 {c-a}살입니다.")

#문자에서 숫자로 변환
# age = "20" -> int(age) / float(age)

#숫자에서 문자로 변환
# age = 20 -> str(age)

age = 20
print(type(str(age)))

height = "172.8"
print(type(float(height)))