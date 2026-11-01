# 嵌套循环
# for循环实现
for day in range(1, 31):
    print(f'今天是第{day}天')
    for group in range(1, 4):
        print(f'今天完成了{group}组仰卧起坐')
    print(f'第{day}天的训练任务完成\n')
print(f'{day}的训练任务顺利完成')
# while循环实现
day = 1
while day <= 30:
    print(f'今天是第{day}天')
    group = 1
    while group <= 3:
        print(f'今天完成了{group}组仰卧起坐')
        group += 1
    print(f'第{day}天的训练任务完成\n')
    day += 1
print(f'{day - 1}的训练任务顺利完成\n')
# 嵌套循环（while）制作9*9乘法表
row = 1
while row <= 9:
    item = 1
    while item <= row:
        print(f'{row}*{item}={row * item}', end='\t')
        item += 1
    row += 1
    print('')

# 嵌套循环（for）制作9*9乘法表
for row in range(1, 10):
    for item in range(1, row + 1):
        print(f'{row}*{item}={row * item}', end='\t')
    print('')