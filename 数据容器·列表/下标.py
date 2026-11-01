# 列表（list）·下标（索引值）
# 下标（索引值）：列表中元素的位置编号（下标不可超出范围，否则会报错）
# 正索引：起始元素为0，随后是1，依次类推
nums = [10, 20, 30, 40, 50]
print(nums[0])
print(nums[1])
print(nums[2])
print(nums[3])
print(nums[4])
# 负索引：起始元素为－1，随后是－2，依次类推
print(nums[-1])
print(nums[-2])
print(nums[-3])
print(nums[-4])
print(nums[-5])
# 定义一个嵌套列表
num1 = [10, 20, 30, [100, 200, 300], 40, 50]
# 取出200
print(num1[3][1])