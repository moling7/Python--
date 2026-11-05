import os, time
from multiprocessing import Process


class SpeakProcess(Process):
    def run(self):
        for index in range(10):
            print(f"我在说话{index}，进程pid是{os.getpid()}，我的父进程是{os.getppid()}")
            time.sleep(1)


class StudyProcess(Process):
    def run(self):
        for index in range(10):
            print(f"我在学习{index}，进程pid是{os.getpid()}，我的父进程是{os.getppid()}")
            time.sleep(1)


if __name__ == "__main__":
    print("我是主进程的【第一行】打印")
    p1 = (
        SpeakProcess()
    )  # 想要传递参数方法和创建实例对象添加属性相同，但不要忘记继承父类方法
    p2 = StudyProcess()
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    print("我是主进程的【最后一行打印】")
