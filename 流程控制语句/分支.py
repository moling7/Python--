# 输入语句
age = input('请输入你的年龄')
print(f'你的年龄是{age}')
# f'······{}'：f-string占位符格式（见第60行代码），{}内输出一个值即可，不同值之间需要进行数据类型的转换，如下所示
print(f'你明年的年龄是{int(age) + 1}')
# 流程控制语句
# 顺序
# 分支（单分支，双分支，多分支，嵌套分支）用if判断，if后加布尔类型
# 注意if格式书写
# 单分支
if age >= '18':
    print('你是一个成年人了')
# 双分支
if age >= '18':
    print('你是一个成年人了')
else:
    print('你是一个未成年人')
# 多分支
age = int(input('请输入你的年龄'))
if age < 18:
    print('你是一个未成年人')
elif age <= 40:
    print('你是一个青年人')
elif age <= 50:
    print('你是一个中年人')
else:
    print('你是一个老年人')
# 嵌套分支
age = int(input('请输入你的年龄'))
level = int(input('请输入你的等级'))
if age >= 18:
    print('你已报名成功')
    print('欢迎你的到来！')
    if level == 1:
        print('比赛结束后，你可以得到一件定制衣服作为会员赠礼')
    elif level == 2:
        print('比赛结束后，你可以得到一双运动鞋作为会员赠礼')
    elif level == 3:
        print('比赛结束后，你可以得到一副耳机作为会员赠礼')
else:
    print('你无法参加该比赛')