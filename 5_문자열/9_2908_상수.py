# 문자열 _ 2908 _ 상수

A, B = map(str, input().split())

a = int(str(A)[::-1])
b = int(str(B)[::-1])

if(a>b):
    print(a)
else:
    print(b)