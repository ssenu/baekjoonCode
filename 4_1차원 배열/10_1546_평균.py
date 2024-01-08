# 1차원 배열 _ 1546 _ 평균

N = int(input())
list=[]

list.extend(map(int,input().split()))

top = max(list)

total = 0
for i in range(N):
    total+=list[i]/top*100
    
print(total/N)

