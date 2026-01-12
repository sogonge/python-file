import random

answer = "apple"
list_answer = []
for i in range(len(answer)):
    list_answer.append(answer[i])
print(list_answer)

x = input("알파벳 입력 >> ")


if x in list_answer:
    print(list_answer.index(x))

