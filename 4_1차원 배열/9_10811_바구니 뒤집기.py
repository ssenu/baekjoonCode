# 1차원 배열 _ 10811 _ 바구니 뒤집기

N, M = map(int,input().split())

list=list(range(1,N+1))

for z in range(M):
    memory=[]
    i, j = map(int,input().split())
    for k in range(i-1, j):
        memory.append(list[k])
    for k in range(i-1, j):
        list[k]=memory[i-k-2]

for a in range(N):
    print(list[a], end=" ")
