# 4_1차원 배열 _ 5597 _ 과제 안 내신 분

list=[]

for i in range(28):
    list.append(int(input()))

for number in range(1, 31):
    if number not in list:
        print(number)