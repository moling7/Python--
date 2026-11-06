import asyncio


# 定义一个协程函数
async def work(n, delay):
    print(f"work{n}开始")
    print(f"work{n}执行")
    # 模拟一个IO等待
    await asyncio.sleep(delay)
    print(f"work{n}结束")
    return f"work的返回值{n}"


async def main():
    print("main开始")
    coroutine1 = work(1, 2)
    coroutine2 = work(2, 2)
    coroutine3 = work(2, 3)
    # 此处会等待coroutine1执行完成
    result1 = coroutine1
    print(result1)
    # 此处会等待coroutine2执行完成
    result2 = coroutine2
    print(result2)
    # 此处会等待coroutine3执行完成
    result3 = coroutine3
    print(result3)
    print("main结束")
    return "我是main的返回值"


# 将协程对象交给事件循环
result = asyncio.run(main())
print(result)
