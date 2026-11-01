# 列表（list）·增删改查（CRUD操作）
# 新增
# 第一种：在列表尾部追加一个元素
# 语法：列表.append(元素)
# append（）为一个函数，前加‘列表.’则表示调用列表的append方法
# 方法：当一个函数隶属于某个对象时，该函数为该对象的一个方法
nums = [10, 20, 30, 40]
nums.append(50)
print(nums)
# 第二种:在列表指定下标处添加一个元素
# 语法：列表.insert(下标，元素)  注意：此时选定下标为新增后所在位置
nums = [10, 20, 30, 40]
nums.insert(2, 25)
print(nums)
# 第三种:将可迭代对象中的内容依次取出，追加到列表尾部
# 语法：列表.extend(可迭代对象)
nums = [10, 20, 30, 40]
range(1, 4)
nums.extend(range(1, 4))
print(nums)
# 删除
# 第一种：删除指定位置的元素，并将删除元素返回
# 语法列表.pop(下标)
nums = [10, 20, 30, 40]
nums.pop(2)
print(nums)
# 第二种：删除列表中第一次出现的指定值
# 语法:列表.remove(值)
nums = [10, 20, 10, 30, 40]
nums.remove(10)
print(nums)
# 第三种：删除列表中所有的元素，变成一个空列表
# 语法：列表.clear()
nums = [10, 20, 30, 40]
nums.clear()
print(nums)
# 第四种：删除指定位置的元素
# 语法：del 列表[下标]
nums = [10, 20, 30, 40]
del nums[1]
print(nums)
# 修改
# 通过下标修改指定位置的元素
# 语法：列表[下标]＝值
nums = [10, 20, 30, 40]
nums[2] = 66
print(nums)
# 查询
# 通过下标获取指定位置的元素
# 语法：列表[下标]
nums = [10, 20, 30, 40]
item = nums[2]
print(item)