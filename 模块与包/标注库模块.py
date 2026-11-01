# 1.Python中的模块分为三类，分别是：标准库模块，自定义模块，第三方模块
# 2.标准库模块：随着Python一起安装到我们电脑上的模块
# 3.有一些标注库模块是通过C语言实现的，这些用C语言实现的模块，又叫做【内置模块】

import copy  # 浅拷贝，深拷贝
import os  # 操作系统相关操作（文件，文件夹，路径系统层面操作）
import random  # 随机数相关（生成随机数，随机选择，洗牌）

# print(copy.__file__)
# print(os.__file__)
# print(random.__file__)
# 以下这些模块为内置模块(无法看到具体实现，也不能用__file__属性)
import time  # 时间相关操作（获取时间、延时、格式化时间等）
import math  # 数学相关（开平方，取绝对值等）
import sys  # Python解释器相关操作

# 创建一个文件夹
# os.mkdir()

# 随机选择一个人
# names=['张三','李四','王五','赵六']
# result=random.choice(names)#生成一个新的
# print(result)

# 洗牌
# names=['张三','李四','王五','赵六']
# random.shuffle(names)#操作原来的
# print(names)

# 休眠（过两秒之后打印ok）
# time.sleep(2)
# print('ok')

# 获取当前时间(%H、%M、%S表示精确时间，%H表24小时，%I表示12小时)
# t1=time.strftime('%H:%M:%S')
# t2=time.strftime('%P %I:%M:%S')#%P 查看为AM或为PM
# print(t1)
# print(t2)

# 开平方
# print(int(math.sqrt(4)))

# 取绝对值
# print(math.fabs(-666))

# 获取当前Python解释器版本
# print(sys.version)
