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
