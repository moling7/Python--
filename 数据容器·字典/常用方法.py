# 字典（dict）·常用方法
# keys方法：用于获取字典中所有的键
d1 = {'张三': 66, '李四': 77, '王五': 88}
result = d1.keys()
print(result)
# keys方法的返回值类型为dict_keys的类型
print(type(result))
# dict_keys类型和列表类似，可以被遍历，但要注意：他不能通过下标访问元素
for item in result:
    print(item)
# 借助内置的list函数可以将dict_keys类型转化为列表
l1 = list(result)
print(l1)
print(type(l1))
# values方法：获取字典中所有的值
d1 = {'张三': 66, '李四': 77, '王五': 88}
result = d1.values()
print(result)
# values方法的返回值类型是dict_values,特点与dict_keys相同
print(type(result))
# items方法：获取字典中所有的键值对（返回的每组键值对以元组形式呈现）
d1 = {'张三': 66, '李四': 77, '王五': 88}
result = d1.items()
print(result)
# items方法返回的类型是dict_items,它的特点也和dict_keys相同
print(type(result))
