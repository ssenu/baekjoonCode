# 문자열 _ 11718 _ 그대로 출력하기

for i in range(100):
    try:
        string = input()
    except EOFError:
        break
    print(string)
    