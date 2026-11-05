from concurrent.futures import ProcessPoolExecutor
import os


# 1.创建【进程池执行器】、使用submit方法提交任务、使用shutdown方法等待任务完成
def work(n):
    print(f"work正在执行任务{n}-----------{os.getpid()}")


if __name__ == "__main__":
    # 创建一个进程池执行器
    print("-------start-------")
    executor = ProcessPoolExecutor(3)
    # 使用submit方法提交任务
    executor.submit(work, 1)
    executor.submit(work, 2)
    executor.submit(work, 3)
    executor.submit(work, 4)
    executor.submit(work, 5)
    print("-------end---------")
