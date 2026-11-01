# 浅拷贝VS深拷贝
import copy

# 直接赋值：两个变量赋值给一个对象，修改其中一个，就会影响另一个（相互影响）
numes1 = [10, 20, 30, 40, 50]
numes2 = numes1
numes2[3] = 66  # 内存地址相同，同时改变
print(numes1)
print(numes2)
# 浅拷贝：创建一个新的外层容器，但内部元素仍然引用原来的对象
numes1 = [10, 20, 30, 40, 50]
numes2 = copy.copy(numes1)
print(id(numes1))
print(id(numes2))
numes2[2] = 66
print(numes1)
print(numes2)
# 浅拷贝存在的问题：嵌套的数据仍然是共享的，修改嵌套数据会相互影响（只能处理第一层）
numes1 = [10, 20, 30, [40, 50]]
numes2 = copy.copy(numes1)
print(id(numes1))
print(id(numes2))
numes2[3][1] = 66
print(numes1)
print(numes2)  # 地址不同，仍影响
# 深拷贝：创建一个新的外层容器，并对其内部的所有【可变子对象】进行递归复制
# 备注：
# 1.深拷贝可以彻底消除数据之间的相互影响
# 2.深拷贝遇到【不可变对象】不会复制，会直接引用
numes1 = [10, 20, 30, [40, 50]]
numes2 = copy.deepcopy(numes1)
numes2[3][1] = 66
print(numes1)
print(numes2)
# 注意点：
# 1.深拷贝只复制可变对象，不可变对象会直接引用
# 2.元组中若只包含不可变对象，则深拷贝没有效果
