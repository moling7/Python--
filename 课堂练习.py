wt = input("请输入一个三位整数")
a = int(wt[0])
b = int(wt[1])
c = int(wt[2])
max=0
if a>b:
    if a>c:
        max=a
    else:
        max=c    
elif b>a:
    if b>c:
        max = b
    else:
        max = c
else:
    if c > a:
        max = c
    else:
        max = a
print(f'最大值为{max}')