# 1.迭代器是惰性计算，不会一次性生成所有结果，所以能显著降低内存占用
# 2.当数据量很大，不确定要用多少结果时，推荐使用迭代器
class Fibo:
    def __init__(self, total):
        # 要生成多少个数
        self.total = total
        # 当前生成到第几个了（计数器/指针）
        self.index = 0
        # 初始的两个值
        self.pre = 1
        self.cur = 1

    def __iter__(self):
        return self

    def __next__(self):
        # 生成足够数量后，抛出StopIteration异常
        if self.index >= self.total:
            raise StopIteration
        # 前两项都是1
        if self.index < 2:
            value = 1
        else:
            # 新的结果等于前两项的和
            value = self.pre + self.cur
            # 更新一下pre，cur
            self.pre = self.cur
            self.cur = value
        # 计数器+1
        self.index += 1
        # 返回value
        return value


f1 = Fibo(10)
for item in f1:
    print(item)


# 不用的迭代器实现(占用内存)
def fibo(total):
    if total <= 0:
        return []
    if total == 1:
        return [1]
    nums = [1, 1]
    for _ in range(2, total):
        nums.append(nums[-1] + nums[-2])
    return nums


f2 = fibo(10)
print(f2)
