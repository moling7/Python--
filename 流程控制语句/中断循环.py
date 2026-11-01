# continue与break在循环中的应用（二者的应用相同）
# continue使该次循环在其后面的内容中断，break使其后内容与后续循环均中断。
# 注意：均只能在所在循环中使用（嵌套循环中不影响外层循环）
for day in range(1, 5):
    print(f'今天是第{day}天')
    print('吃饭')
    if day == 2:
        continue
    print('睡觉')