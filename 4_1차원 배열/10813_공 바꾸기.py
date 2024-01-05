# 1차원 배열 6) 10813 _ 공 바꾸기

N, M = map(int,input().split())

list = list(range(1, N+1))

for k in range(M):
    i, j = map(int,input().split())
    list[i-1], list[j-1] = list[j-1], list[i-1]


for a in range(N):
    print(list[a], end=" ")