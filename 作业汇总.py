a = float(input("请输入本月使用的流量"))
b = 30
if a <= 8:
    c = 0
elif 8 < a <= 13:
    c = (a - 8) * 2
else:
    c = (13 - 8) * 2 + (a - 13) * 3
x = b + c
print(f"本月的套餐总费用为{x:.2f}")


print("*" * 20)


a = int(input("请输入购票人数"))
list1 = input("请输入每个观众的年龄,年龄间以逗号分隔").split(",")
list2 = []
for i in list1:
    list2.append(int(i))
c = 0
for index in list2:
    if index < 12:
        c += 20
    elif 12 <= index <= 59:
        c += 40
    else:
        c += 25
if a < 5:
    print(f"折扣前总价为{c}，实付为{c}")
else:
    print(f"折扣前总价{c}，为实付为{c*0.9}")


print("*" * 20)


print("账户初始余额为500元")
a = 500
while True:
    x = int(
        input(
            "输入 1 查询余额，输入 2 存款，输入 3 取款，输入 0 退出(存款与取款需大于零)"
        )
    )
    print()
    if x == 1:
        print(f"余额为{a}")
        continue
    elif x == 2:
        b1 = int(input("请输入存款金额"))
        a += b1
    elif x == 3:
        b2 = int(input("请输入取款金额"))
        if b2 <= a:
            a -= b2
        else:
            print("您的存款不足")
    elif x == 0:
        print("您已退出")
        break
    else:
        print("无效操作")


print("*" * 20)


y = int(input("请输入一个年份"))
m = int(input("请输入一个月份"))
a = [1, 3, 5, 7, 8, 10, 11]
b = [4, 6, 9, 12]
if (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0):
    if m in range(1, 13):
        if m in a:
            print("31天")
        elif m in b:
            print("30天")
        elif m == 2:
            print("29天")
    else:
        print("月份无效")
else:
    if m in range(1, 13):
        if m in a:
            print("31天")
        elif m in b:
            print("40天")
        elif m == 2:
            print("28天")
    else:
        print("月份无效")


print("*" * 20)


row = 1
for row in range(1, 13):
    if row % 6 != 0:
        if row % 4 != 0:
            print(f"{row}", end="\t")
        else:
            print(f"{row}", end="\n")
    elif row % 6 == 0:
        if row % 4 != 0:
            print(f"X", end="\t")
        else:
            print(f"X", end="\n")
