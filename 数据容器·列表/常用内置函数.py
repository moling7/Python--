# 列表（list）·常用内置函数（以下适用于所有的数据容器）
# 1.sorted(数据容器，reverse=布尔值)
# 对容器进行排序，从小到大，不会改变原容器，返回值是经过排序的新容器（reverse用于控制排序方式）
# 1.1若干列容器中的元素：都是数字，按照数字大小顺序排序
# 1.2若干列容器中的元素：既有数字又有字符串会报错
# 1.3若干列容器中的元素：都是字符串，按照Unicode编码大小进行排序
nums = [10, 82, 83, 37, 28]
result = sorted(nums)
print(nums)  # 不改变原容器
print(result)
result = sorted(nums, reverse=True)
print(result)
# 2.len(数据容器)
# 获取容器中元素的个数，返回值为元素个数
nums = [10, 82, 83, 37, 28]
result = len(nums)
print(result)
# 3.max（数据容器）
# 获得数据容器中或多个值中的最大值,返回值为最大值
# 3.1如果容器中的元素：如果都是数字，那max返回的就是最大的数
# 3.2如果容器中的元素：即有数字又有字符串会报错
# 3.3如果容器中的元素：都是字符串，max会返回Unicode编码最大的字符
nums = [10, 82, 83, 37, 28]
result = max(nums)
print(result)
# 4.min（数据容器）
# 获得数据容器中或多个值中的最小值，返回值为最小值
# min函数的使用方式与注意点和max函数相同，只不过返回的是最小值
nums = [10, 82, 83, 37, 28]
result = min(nums)
print(result)
# sum(数据容器)     注意：字符串无法使用sum函数！！！！！
# 对容器中所有元素进行求和（只能为数值类型）返回值为所有元素的和
nums = [10, 82, 83, 37, 28]
result = sum(nums)
print(result)