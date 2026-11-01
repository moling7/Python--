# 列表（list）·循环遍历
# 遍历：把容器中的元素依次取出，并对它们进行处理的过程（两种方式while，for循环）
# while循环遍历列表
# 定义一个成绩列表，将成绩依次取出
goal = [28, 288, 19, 20, 38]
index = 0
while index < len(goal):
    print(goal[index])
    index += 1
# for循环遍历列表
# 方法一
goal = [28, 288, 19, 20, 38]
for item in goal:  # 遍历可迭代对象
    print(item)
# 方法二
goal = [28, 288, 19, 20, 38]
for index in range(len(goal)):
    print(goal[index])
# 方法三(enumerate同时得到下标和元素)
goal = [28, 288, 19, 20, 38]
for index, item in enumerate(goal, start=5):
    print(index, item)
# enumerate作为一个内置函数可以接收第二个参数