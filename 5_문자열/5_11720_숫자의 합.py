# 문자열 _ 11720 _ 숫자의 합

N = int(input())
S = input()
T = 0

for i in range(N):
    T += int(S[i])

print(T)