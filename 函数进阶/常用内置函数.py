# 常用内置函数
# 一、输入与输出
# print()==>输出指定内容
# 完整参数：print(*objects,sep='',end='\n',file=sys.stdout,flush=False)
# 参数详解：
# 1.objects:要输出的内容
# 2.sep：分隔符
# 3.end：结束符
# 4.file：输出位置(改变后可在其他文件中输出)
# 5.flush：是否立即刷新
# f=open('a.txt','w',encoding='utf-8')#修改输出位置
# print(10,20,30,40,sep='-',end='!',file=f)
# 制作加载效果(缓慢加载)
# import time
# 第一种进度条
# print('加载中',end='')
# for i in range(5):
#    print('.',end='',flush=True)#加flush=True不进行缓存
#    time.sleep(0.5)
# print('完成！',end='')
# 第二种进度条
# for i in range(1,101):
#    print(f'\r已加载{i}%',end='',flush=True)#加flush=True不进行缓存
#    time.sleep(0.1)
# input()==>获取用户输入
# 二、类型转换
# int()====>转为整数
# float()==>转为浮点数
# str()====>转为字符串
# bool()===>转为布尔值
# list()===>转为列表
# tuple()==>转为元组
# set()====>转为集合
# dict()===>转为字典
# 三、数学相关
# abs()=====>取绝对值
# print(abs(-9))
# round()===>四舍五入
# 注意：round函数的四舍五入，是银行家舍入法：小于5就舍，大于5就入，等于5看奇偶（奇入偶舍）
# print(round(3.5))
# print(round(4.5))
# print(round(3.2))
# print(round(7.5432,2)) 传入第二个参数为保留小数位数
# pow()=====>次方
# print(pow(2,4))
# print(pow(2,4,5)) 传入第三个参数为取该数的模（取余）
# divmod()==>商和余数
# print(divmod(20,3)) 包裹在元组里
# max()=====>最大值（支持key函数）
# min()=====>最小值（支持key函数）
# sum()=====>求和
# map()=====>加工一组数据
# filter()==>按条件过滤数据（支持key函数）
# reduce()==>合并计算（需导入functools）
# sorted()==>排序（支持key函数）
# 四、数据容器
# len()========>获取容器中元素的个数
# range()======>生成一个数字序列（可用于循环）
# for i in range(0,10,2):
#    print(i)
# sorted()=====>对序列进行排序，返回新列表
# enumerate()==>给序列添加索引
# zip()========>给多个序列一一配对(组合为元组)
# names=('张三','李四','王五') 少元素并不会报错
# scores=[50,60,70]
# result=zip(names,scores)
# print(list(result))
# 五、类型判断与对象相关
# type()========>查看类型
# isinstance()==>判断类型
# issubclass()==>判断两个类的继承关系
# id()==========>查看对象的内存地址
# 六、逻辑判断相关
# all()===>全为真则返回True
# any()===>有一个为真即可
# 七、字符串辅助相关
# ord()===>查看字符的Unicode编码值
# chr()===>将Unicode编码值转为字符
