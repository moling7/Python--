from concurrent.futures import ThreadPoolExecutor, as_completed
import os, time
from threading import get_native_id, RLock


# 1.创建【线程池执行器】、使用submit方法提交任务、使用shutdown方法等待任务完成
def work(n, lock):
    with lock:
        print(f"work正在执行任务{n}-----------{get_native_id()}")
    time.sleep(1)


if __name__ == "__main__":
    # 创建一个线程池执行器
    print("-------start-------")
    # 创建一个线程锁
    lock = RLock()
    executor = ThreadPoolExecutor(3)
    # 使用submit方法提交任务（submit只负责“提交任务，不会阻塞主进程”）
    executor.submit(work, 1, lock)
    executor.submit(work, 2, lock)
    executor.submit(work, 3, lock)
    executor.submit(work, 4, lock)
    executor.submit(work, 5, lock)
    executor.submit(work, 6, lock)
    executor.submit(work, 7, lock)
    # shutdown的作用：不再接收新的任务
    # wait=True的作用:阻塞主进程，等待进程池中所有任务执行完毕
    executor.shutdown(wait=True)
    print("-------end---------")


# 2.获取子进程执行后的返回结果（False类的实例对象+result方法）
def work(n, lock):
    with lock:
        print(f"work正在执行任务{n}-----------{get_native_id()}")
    time.sleep(1)
    return f"我是任务{n}的结果"


if __name__ == "__main__":
    # 创建一个线程池执行器
    print("-------start-------")
    # 创建一个线程锁
    lock = RLock()
    executor = ThreadPoolExecutor(3)
    # 使用submit方法提交任务（submit只负责“提交任务，不会阻塞主进程”）
    future = [executor.submit(work, index, lock) for index in range(1, 8)]
    # 阻塞主线程，等待线程池中所有任务执行完毕
    executor.shutdown(wait=True)
    # 打印结果
    for f in future:
        print(f.result())
    print("-------end---------")


# 3.使用as_completed:按“完成顺序”获取结果
def work(n, lock):
    with lock:
        print(f"work正在执行任务{n}-----------{get_native_id()}")
    if n == 1:
        time.sleep(15)
    elif n == 2:
        time.sleep(10)
    else:
        time.sleep(1)
    return f"我是任务{n}的结果"


if __name__ == "__main__":
    # 创建一个线程池执行器
    print("-------start-------")
    # 创建一个线程锁
    lock = RLock()
    executor = ThreadPoolExecutor(3)
    # 使用submit方法提交任务（submit只负责“提交任务，不会阻塞主进程”）
    future = [executor.submit(work, index, lock) for index in range(1, 8)]
    # 收集每个线程返回的结果
    result_list = []
    # 打印结果
    for f in as_completed(future):
        result_list.append(f.result())
    # 阻塞主线程，等待线程池中所有任务执行完毕
    executor.shutdown(wait=True)
    # 打印最终的结果
    print(result_list)
    print("-------end---------")


# 4.使用add_done_callback方法，为任务添加完成时的回调函数
def work(n, lock):
    with lock:
        print(f"work正在执行任务{n}-----------{get_native_id()}")
    if n == 1:
        time.sleep(15)
    elif n == 2:
        time.sleep(10)
    else:
        time.sleep(1)
    return f"我是任务{n}的结果"


if __name__ == "__main__":
    # 创建一个线程池执行器
    print("-------start-------")
    # 创建一个线程锁
    lock = RLock()
    executor = ThreadPoolExecutor(3)
    # 收集每个线程返回的结果
    result_list = []

    def done_func(f):
        result_list.append(f.result())

    # 使用submit提交任务，并指定回调函数
    for index in range(1, 8):
        f = executor.submit(work, index, lock)
        f.add_done_callback(done_func)
    # 阻塞主线程，等待线程池中所有任务执行完毕
    executor.shutdown(wait=True)
    # 打印最终的结果
    print(result_list)
    print("-------end---------")


# 5.使用map方法批量提交任务（注意：map方法是‘阻塞’的，并且得到结果的顺序，与任务分配的顺序是一致的）
def work(n, lock):
    with lock:
        print(f"work正在执行任务{n}-----------{get_native_id()}")
    if n == 1:
        time.sleep(15)
    elif n == 2:
        time.sleep(10)
    else:
        time.sleep(1)
    return f"我是任务{n}的结果"


if __name__ == "__main__":
    # 创建一个线程池执行器
    print("-------start-------")
    # 创建一个线程锁
    lock = RLock()
    executor = ThreadPoolExecutor(3)
    # 使用map方法批量提交任务
    result = executor.map(
        work, [1, 2, 3, 4, 5, 6, 7], [lock, lock, lock, lock, lock, lock, lock]
    )
    # 打印最终的结果
    print(list(result))
    # 阻塞主线程，等待线程池中所有任务执行完毕
    executor.shutdown(wait=True)
    print("-------end---------")


# 6.使用with：线程池的“自动回收”写法，离开with代码块时自动执行shutdown(wait=True)
def work(n, lock):
    with lock:
        print(f"work正在执行任务{n}-----------{get_native_id()}")
    if n == 1:
        time.sleep(15)
    elif n == 2:
        time.sleep(10)
    else:
        time.sleep(1)
    return f"我是任务{n}的结果"


if __name__ == "__main__":
    # 创建一个线程池执行器
    print("-------start-------")
    with ThreadPoolExecutor(3) as executor:
        # 创建一个线程锁
        lock = RLock()
        # 使用map方法批量提交任务
        result = executor.map(
            work, [1, 2, 3, 4, 5, 6, 7], [lock, lock, lock, lock, lock, lock, lock]
        )
        # 打印最终的结果
        print(list(result))
    # 阻塞主线程，等待线程池中所有任务执行完毕
    executor.shutdown(wait=True)
    print("-------end---------")
