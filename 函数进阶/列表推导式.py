# 列表推导式
# 列表推导式：用一条简洁语句，从可迭代对象中，生成新列表的语法结构
# 备注：列表推导式本质上是对for循环＋append（）的一种简写形式
# 语法格式：[表达式 for 变量 in 可迭代对象]
# 需求：将列表中的元素变为原来的2倍，得到的是一个新的列表
# 方式一：用map函数
nums = [19, 39, 28, 30, 27]
result = map(lambda n: n * 2, nums)
print(list(result))
# 方法二：用for循环＋append（）
nums = [19, 39, 28, 30, 27]
list1 = []
for n in nums:
    list1.append(n * 2)
print(list1)
# 方式三：用列表推导式
nums = [19, 39, 28, 30, 27]
result = [n * 2 for n in nums]
print(result)
# 带条件的列表推导式
nums = [19, 39, 28, 30, 27]
result = [n * 2 for n in nums if n >= 20]  # 不符合条件的被舍去
print(result)
# 字典推导式
names = ["张三", "李四", "王五"]
scores = [50, 60, 70]
result = {names[i]: scores[i] for i in range(len(names))}
print(result)
# 集合推导式
names = ["张三", "李四", "王五"]
result = {n + "!" for n in names}
print(result)
# Python无元组推导式
