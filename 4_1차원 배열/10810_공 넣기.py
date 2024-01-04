# 1차원 배열 5) 10810 _ 공 넣기

N, M = map(int,input().split())

list = [0] * N

for z in range(M):
    i, j, k = map(int,input().split())
    for o in range(i, j+1):
        list[o-1] = k


for a in range(N):
    print(list[a], end=" ")
