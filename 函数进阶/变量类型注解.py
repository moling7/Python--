# scores是一个元组，其中为不可变变量，并且元组中的元素为int类型只有一个
scores: tuple[int] = (666,)  # 元组只有一个元素末尾要用逗号
# scores是一个元组，让元组中有n个元素，且每个元素都是int类型的
scores: tuple[int, ...] = (12, 13, 14, 35, 6)
# scores是一个元组，让元组中有n个元素，元素是int或str类型
scores: tuple[int | str, ...] = (12, 13, 14, "hello world", "你好", "deepseek")
# Python会根据初始赋值推导变量的类型
# 1.对于普通变量：后续如果改变类型，不会报错
# 2.对于容器变量：要求内部元素类型必须与推导出来一致，否则会报错
