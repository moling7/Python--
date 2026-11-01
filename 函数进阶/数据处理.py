# 数据处理·map函数
# map函数：对一组数据中的每一个元素，统一执行某种操作（加工），并生成一组新数据（不改变原数据）
# 语法格式：map（操作函数,可迭代对象）
# 统一数据处理
nums = [10, 20, 30, 40, 50, 66, 72]


def double(x):  # 此处用匿名函数更简单
    return x * 2


map(double, nums)
# map函数的返回值是一个迭代器对象，需要我们去手动遍历，或者去数据类型的转换
result = map(double, nums)
# print(result)    #结果为迭代器对象
# print(list(result))    #数据转换为列表
# for x in result:    #循环遍历结果
#    print(x)
# 字符串转换(调用.upper()方法，将字符串变为大写)
nums = ("hallo", "world", "happy")
result = map(lambda x: x.upper(), nums)
print(tuple(result))  # 数据容器类型不一定要相同，可以换为别的字符串
# 类型转换
set1 = {"1", "2", "3"}
result = map(int, set1)
print(set(result))
# 注意点
# 1.延迟执行：map不会立刻计算，只有在“需要结果”时才执行计算
# 2.返回的是迭代器对象，且一旦遍历完成，就会被“耗尽”（空的数据容器，若不想被转换，则结果被变量接受，打印变量）
# 3.map不会影响元素数量
# 数据处理·filter函数
# filter函数：从一组数据中筛选出符合条件的元素（过滤），并组成一组新数据
# 语法格式：filter(过滤函数，可迭代对象)
# 筛选数值
nums = [10, 20, 30, 40, 50, 60]
result = filter(lambda n: n > 30, nums)
print(list(result))
# 筛选成年人
person = [
    {"name": "张三", "age": 15, "gender": "男"},
    {"name": "李四", "age": 18, "gender": "男"},
    {"name": "王五", "age": 22, "gender": "男"},
    {"name": "赵六", "age": 19, "gender": "女"},
]
result = filter(lambda p: p["age"] >= 18, person)
print(list(result))
# 过滤非法字符串
name = ["张三", "李四", None, "王五", ""]
result = filter(lambda n: n, name)
print(list(result))
# 注意点
# 1.延迟执行：filter不会立刻计算，只有在“需要结果”时才执行计算
# 2.返回的是迭代器对象，且一旦遍历完成，就会被“耗尽”（空的数据容器，若不想被转换，则结果被变量接受，打印变量）
# 3.filter会影响元素数量
# filter函数的特殊用法：如果不传递过滤函数，那么会自动过滤掉“假值”
data = [0, 1, 2, [], (), "", 7]
result = filter(None, data)  # 不传入过滤函数时，原位置用None代替
print(list(result))
# 数据处理·sorter函数
# sorted函数：对一组数据进行排序，返回一组新数据
# 语法格式：sorted(可迭代对象，key=xxx,reverse=xxx)
# 数字排序
nums = [18, 84, 39, 82, 38, 48, 93]
result = sorted(nums)  # 从小到大，若想要从大到小，让reverse＝True
print(result)  # 能直接打印结果
# 按照字符串长度进行排序
names = ["python", "java", "sql", "c++"]
result = sorted(names, key=len)
print(result)
# 根据字典中的某个字段进行排序
person = [
    {"name": "张三", "age": 15, "gender": "男"},
    {"name": "李四", "age": 18, "gender": "男"},
    {"name": "王五", "age": 22, "gender": "男"},
    {"name": "赵六", "age": 19, "gender": "女"},
]
result = sorted(person, key=lambda p: p["age"])
print(result)
# 之前的max函数，min函数，也可以传递key参数，用于设置筛选依据
# 数据处理·reduce函数
# reduce函数：将一组数据不断“合并”，最终归并成一个结果
# 语法格式：reduce(合并函数，可迭代对象，初始值)
# 备注：reduce函数需要从functools模块中引入才能使用
# 从functools模块中引入reduce函数
from functools import reduce

# 数值统计
# 1.函数调用
nums = [1, 2, 3, 4, 5, 6, 7]


def count(a, b):
    return a + b


result = reduce(count, nums)
print(result)
# 2.匿名函数调用
nums = [1, 2, 3, 4, 5, 6, 7]
result = reduce(lambda a, b: a + b, nums, 10)
print(result)
# 字符串的拼接
names = ["python", "java", "sql", "c++"]
result = reduce(lambda a, b: a + b, names)
print(result)
