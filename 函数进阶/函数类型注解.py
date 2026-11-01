# 函数类型注解：给函数的【参数】与【返回值】添加类型注解
# 语法格式：函数名(参数1:类型, 参数2:类型, ...) -> 返回值类型:
# 设置参数注解，设置返回值注解
def add(x: int, y: int) -> int:
    res = x + y
    return res


add(66, 72)


# 参数有默认值（Python会推到参数类型），设置返回值类型
def add(x=1, y=1) -> int:
    res = x + y
    return res


add(66, 72)


# 设置多个返回值的类型注解
def show_nums_info(nums: list[int]) -> tuple[int, int, float]:
    max_value = max(nums)
    min_value = min(nums)
    result = max_value / min_value
    return max_value, min_value, result


n = show_nums_info([1, 2, 3, 4, 5])
print(n)


# 设置*args的类型注解，让args中只能传入int类型的参数
def show_info(*args: int) -> tuple[int, int, float]:
    max_value = max(args)
    min_value = min(args)
    result = max_value / min_value
    return max_value, min_value, result


n = show_info(10, 20, 30, 40, 50)
print(n)


# 设置**kwargs的类型注解，让kwargs中参数的值是str类型或int类型
def show_info(**kwargs: str | int):
    return kwargs


n = show_info(name="Alice", age=18, gender="男")
print(n)


# 获取函数的注解信息
def add(x: int, y: int) -> int:
    res = x + y
    return res


add(66, 72)
print(add.__annotations__)
