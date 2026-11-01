# 内存分析(id()函数能够查看内存存放的地址)
a = 666  # a、b在同一个栈中，666在堆中，a、b均对应同一个值，两者的地址相同
b = a
print(id(a))
print(id(b))
a = 888
print(id(a))
print(id(b))
del b
print('-' * 30)
# Python中常见的不可变对象：int,float,bool,str,tuple,frozenset,None
# Python常见的可变对象：list,dict,set,自定义类的实例对象
list = ['张三', '李四', '王五']
print(id(list))
print(id(list[0]))
list[0] = '阿三'
print(id(list))
print(id(list[0]))
