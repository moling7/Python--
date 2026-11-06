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
    # asyncio.create_tast会把一个协程对象包装成一个可被事件循环调度的任务，并注册到事件循环中
    task1 = asyncio.create_task(work(1, 2))
    task2 = asyncio.create_task(work(2, 2))
    task3 = asyncio.create_task(work(2, 3))
    # 此处会等待coroutine1执行完成
    result1 = await task1
    print(result1)
    # 此处会等待coroutine2执行完成
    result2 = await task2
    print(result2)
    # 此处会等待coroutine3执行完成
    result3 = await task3
    print(result3)
    print("main结束")
    return "我是main的返回值"


# 将协程对象交给事件循环
result = asyncio.run(main())
print(result)
