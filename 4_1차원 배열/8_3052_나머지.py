# 1차원 배열 _ 3052 _ 나머지

list=[]
cnt_list = []

for i in range(10):
    list.append(int(input())%42)

for i in range(10):
    if list[i] not in cnt_list:
        cnt_list.append(list[i])

print(len(cnt_list))