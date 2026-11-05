from concurrent.futures import ProcessPoolExecutor, as_completed
import os, time


# 1.创建【进程池执行器】、使用submit方法提交任务、使用shutdown方法等待任务完成
def work(n):
    print(f"work正在执行任务{n}-----------{os.getpid()}")
    time.sleep(1)


if __name__ == "__main__":
    # 创建一个进程池执行器
    print("-------start-------")
    executor = ProcessPoolExecutor(3)
    # 使用submit方法提交任务（submit只负责“提交任务，不会阻塞主进程”）
    executor.submit(work, 1)
    executor.submit(work, 2)
    executor.submit(work, 3)
    executor.submit(work, 4)
    executor.submit(work, 5)
    executor.submit(work, 6)
    executor.submit(work, 7)
    # shutdown的作用：不再接收新的任务
    # wait=True的作用:阻塞主进程，等待进程池中所有任务执行完毕
    executor.shutdown(wait=True)
    print("-------end---------")


# 2.获取子进程执行后的返回结果（False类的实例对象+result方法）
def work(n):
    print(f"work正在执行任务{n}-----------{os.getpid()}")
    time.sleep(1)
    return f"我是任务{n}的结果"


if __name__ == "__main__":
    # 创建一个进程池执行器
    print("-------start-------")
    executor = ProcessPoolExecutor(3)
    # 使用submit方法提交任务（submit只负责“提交任务，不会阻塞主进程”）
    # future1 = executor.submit(work, 1)
    # future2 = executor.submit(work, 2)
    # future3 = executor.submit(work, 3)
    # future4 = executor.submit(work, 4)
    # future5 = executor.submit(work, 5)
    # future6 = executor.submit(work, 6)
    # future7 = executor.submit(work, 7)
    futures = [executor.submit(work, index) for index in range(1, 8)]
    # shutdown的作用：不再接收新的任务
    # wait=True的作用:阻塞主进程，等待进程池中所有任务执行完毕
    executor.shutdown(wait=True)
    for f in futures:
        print(f.result())
    print("-------end---------")


# 3.使用as_completed:按“完成顺序”获取结果
def work(n):
    print(f"work正在执行任务{n}-----------{os.getpid()}")
    if n == 1:
        time.sleep(15)
    elif n == 2:
        time.sleep(10)
    else:
        time.sleep(1)
    return f"我是任务{n}的结果"


if __name__ == "__main__":
    print("-------start-------")
    # 创建一个进程池执行器
    executor = ProcessPoolExecutor(3)
    # 使用submit方法提交任务（submit只负责“提交任务，不会阻塞主进程”）
    futures = [executor.submit(work, index) for index in range(1, 8)]
    # 准备一个result_list去收集任务的具体结果
    result_list = []
    # 存储每个任务的结果
    for f in as_completed(futures):
        result_list.append(f.result())
    executor.shutdown(wait=True)
    # 遍历打印出每个任务结果
    for _ in result_list:
        print(_)
    print("-------end---------")


# 4.使用add_done_callback方法，为任务添加完成时的回调函数
def work(n):
    print(f"work正在执行任务{n}-----------{os.getpid()}")
    time.sleep(1)
    return f"我是任务{n}的结果"


if __name__ == "__main__":
    print("-------start-------")
    executor = ProcessPoolExecutor(3)
    # 准备一个result_list去收集任务的具体结果
    result_list = []

    # 任务完成后的回调函数
    def done_func(future):
        result_list.append(future.result())

    # 开启7个任务，并指定回调函数
    for index in range(1, 8):
        f = executor.submit(work, index)
        f.add_done_callback(done_func)
    # 等所有任务都完成
    executor.shutdown(wait=True)
    # 遍历打印最终结果（按“完成的顺序”获取）
    for _ in result_list:
        print(_)
    print("-------end---------")


# 5.使用map方法批量提交任务（注意：map方法是‘阻塞’的，并且得到结果的顺序，与任务分配的顺序是一致的）
def work(n):
    print(f"work正在执行任务{n}-----------{os.getpid()}")
    if n == 1:
        time.sleep(15)
    elif n == 2:
        time.sleep(10)
    else:
        time.sleep(1)
    return f"我是任务{n}的结果"


if __name__ == "__main__":
    print("-------start-------")
    executor = ProcessPoolExecutor(3)
    # 通过map方法批量提交任务（结果按照顺序来）
    result = executor.map(work, [1, 2, 3, 4, 5, 6, 7])
    print(result)
    # 等所有任务都完成
    executor.shutdown(wait=True)
    print("-------end---------")


# 6.使用with：进程池的“自动回收”写法，离开with代码块时自动执行shutdown(wait=True)
def work(n):
    print(f"work正在执行任务{n}-----------{os.getpid()}")
    if n == 1:
        time.sleep(15)
    elif n == 2:
        time.sleep(10)
    else:
        time.sleep(1)
    return f"我是任务{n}的结果"


if __name__ == "__main__":
    print("-------start-------")
    with ProcessPoolExecutor(3) as executor:
        # 通过map方法批量提交任务（结果按照顺序来）
        result = executor.map(work, [1, 2, 3, 4, 5, 6, 7])
        print(result)
        # 等所有任务都完成
    print("-------end---------")
