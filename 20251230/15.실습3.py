#조건문
""" id_1 = "1234"
pw_1 = "5678"

id = input("아이디를 입력하세요: ")
pw = input("비밀번호를 입력하세요: ")

if id_1 == id:
    if pw == pw_1:
        print("로그인이 완료되었습니다.")
    else:
        print("비밀번호가 틀렸습니다.")
else:
    print("아이디가 틀렸습니다.") """

#다중, 중첩 조건문
#로그인을 하고,
#사용한 금액이 어느정도인가요? input
#1천만원 / 5천만원 / 1억
#등급 어떤 등급이고, 혜택은 어떤 게 있다.

""" id_1 = "1234"
pw_1 = "5678"

total1 = 10000000
total2 = 50000000
total3 = 100000000

id = input("아이디를 입력하세요: ")
pw = input("비밀번호를 입력하세요: ")

if id_1 == id:
    if pw == pw_1:
        print("로그인이 완료되었습니다.")
        q_1 = int(input("이번 시즌 사용한 금액이 어느정도인가요?(숫자만 입력)"))
        if q_1 >= total3:
            print("축하드립니다! S등급입니다!")
            print("등급혜택으로 50만원 상당의 상품권 증정되었습니다.")        
        elif q_1 >= total2:
            print("축하드립니다! A등급입니다!")
            print("등급혜택으로 10만원 상당의 상품권 증정되었습니다.")
        elif q_1 >= total1:
            print("B등급입니다!")
            print("등급혜택으로 1만원 상당의 상품권 증정되었습니다.")
        else:
            print("이번 시즌 등급혜택이 없습니다.")
    else:
        print("아이디나 비밀번호가 틀렸습니다.")
else:
    print("아이디나 비밀번호가 틀렸습니다.") """

#여러분의 지갑에 얼마 있나요? 카드에
#20000원 이상 오늘 점심은... 치킨이다!
#10000원 -> 떡볶이다!
#1000원 -> 굶는다!

""" t = "오늘 점심은..."
cash = int(input("여러분의 지갑에 얼마가 들어있나요?"))

if cash >= 20000:
    print(t,"치킨이다!")
elif cash >= 10000:
    print(t, "떡볶이다!")
elif cash >= 1000:
    print(t, "굶는다!")
elif cash < 1000:
    print("저축하자!")
else:
    print("정확한 금액을 입력해주세요.") """

t = "오늘 점심은..."
cash = input("여러분의 지갑에 얼마가 들어있나요?")

if type(cash) == str:
    print("숫자로만 입력해주세요.")
    cash = input("여러분의 지갑에 얼마가 들어있나요?")
    if int(cash) >= 20000:
        print(t,"치킨이다!")
    elif int(cash) >= 10000:
        print(t, "떡볶이다!")
    elif int(cash) >= 1000:
        print(t, "굶는다!")
    elif int(cash) < 1000:
        print("저축하자!")
    else:
        print("정확한 금액을 입력해주세요.")
else:
    if int(cash) >= 20000:
        print(t,"치킨이다!")
    elif int(cash) >= 10000:
        print(t, "떡볶이다!")
    elif int(cash) >= 1000:
        print(t, "굶는다!")
    elif int(cash) < 1000:
        print("저축하자!")
    else:
        print("정확한 금액을 입력해주세요.")
