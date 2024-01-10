# 문자열 _ 10809 _ 알파벳 찾기

S = input()

for i in range(97, 123):
    if chr(i) in S:
        print(S.index(chr(i)), end=" ")
    else :
        print(-1, end=" ")