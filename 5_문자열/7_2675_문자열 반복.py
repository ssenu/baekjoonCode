# 문자열 _ 2675 _ 문자열 반복

T = int(input())

for i in range(T):
    R, S = map(str, input().split())
    for k in range(len(S)):
        print(S[k]*int(R), end="")
    print("")

