# 集合·常用方法
# 1.语法：集合A.difference(集合B)
# 作用：找出集合A中不同于集合B的元素（集合A与集合B都不变）
# 返回值：一个新的集合(属于集合A，不属于集合B的元素)
s1 = {11, 22, 30, 20, 9, 40, 50, 77, 80}
s2 = {10, 20, 30, 40, 50, 60, 70, 80, 90}
result = s1.difference(s2)
print(result)
# 2.语法：集合A.difference_update(集合B)
# 作用：从集合A中删除属于集合B的元素（集合A会被修改，集合B不会）
# 返回值：无
s1 = {11, 22, 30, 20, 9, 40, 50, 77, 80}
s2 = {10, 20, 30, 40, 50, 60, 70, 80, 90}
s1.difference_update(s2)
print(s1)
print(s2)
# 3.语法：集合A.union(集合B)
# 作用：合并两个集合，且集合A和集合B均不变
# 返回值：一个新的集合(重复元素去重)
s1 = {11, 22, 30, 20, 9, 40, 50, 77, 80}
s2 = {10, 20, 30, 40, 50, 60, 70, 80, 90}
result = s1.union(s2)
print(result)
# 4.集合A.issubset(集合B)
# 作用：判断集合A是否为集合B的子集
# 规则：如果集合A中的所有元素都在集合B中，那就返回True，否则返回False
# 返回值：布尔值
s1 = {11, 22, 30, 20, 9, 40, 50, 77, 80}
s2 = {10, 20, 30, 40, 50, 60, 70, 80, 90}
s3 = {10, 20, 30, 40, 50}
result1 = s1.issubset(s2)
result2 = s3.issubset(s2)
print(result1)
print(result2)
# 5.集合A.issuperset(集合B)
# 作用：判断集合A是否为集合B的超集
# 规则：如果集合A中包含了集合B中的所有元素，返回True，否则返回False
# 返回值：布尔值
s1 = {11, 22, 9, 30, 77, 40, 38, 90}
s2 = {10, 20, 30, 40, 50, 60, 70, 80, 90}
s3 = {10, 20, 30, 40, 50}
result1 = s1.issuperset(s2)
result2 = s2.issuperset(s3)
print(result1)
print(result2)
# 5.集合A.isdisjoint(集合B)
# 作用：判断集合A与集合B是否没有交集
# 规则：如果没有交集返回True，但凡有一个公共元素返回False
# 返回值：布尔值
s1 = {11, 22, 33, 44, 55, 66}
s2 = {10, 20, 30, 40, 50, 60, 70, 80, 90}
s3 = {10, 20, 30, 40, 50}
result1 = s1.isdisjoint(s2)
result2 = s2.isdisjoint(s3)
print(result1)
print(result2)
