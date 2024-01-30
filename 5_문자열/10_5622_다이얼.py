# 문자열 _ 5622 _ 다이얼

list=[]

list=input()

time = 0

for i in range(0, len(list), 1):
    if list[i] in ['A','B','C']:
        time+=3
    elif list[i] in ['D','E','F']:
        time+=4
    elif list[i] in ['G','H','I']:
        time+=5
    elif list[i] in ['J','K','L']:
        time+=6
    elif list[i] in ['M','N','O']:
        time+=7
    elif list[i] in ['P','Q','R','S']:
        time+=8
    elif list[i] in ['T','U','V']:
        time+=9
    elif list[i] in ['W','X','Y','Z']:
        time+=10

print(time)