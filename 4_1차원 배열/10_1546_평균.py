# 1차원 배열 _ 1546 _ 평균

N = int(input())
list=[]

list.extend(map(int,input().split()))

top = max(list)

list=list/top

print(list)

# 아직 다 안함