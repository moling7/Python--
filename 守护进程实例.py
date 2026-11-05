# -*- coding: utf-8 -*-
"""
守护进程（daemon）最简单的演示

一句话：
    给子进程设了 daemon=True，主进程一退出，子进程就被直接杀掉。

运行：
    python daemon_demo.py
"""

import time
from multiprocessing import Process


def work(name, seconds):
    """子进程要干的活：每秒打一次招呼，一共打 seconds 次。"""
    for i in range(1, seconds + 1):
        # flush=True 意思是"马上打印出来，别攒着"。
        # 子进程要是被突然杀掉，攒在缓冲区里还没打印的内容会一起丢掉。
        print(f"  {name}：第 {i} 次", flush=True)
        time.sleep(1)
    print(f"  {name}：我干完了", flush=True)


if __name__ == "__main__":
    # 这行 if 在 Windows 上是必须的：
    # 子进程启动时要重新 import 这个文件，
    # 没有它，子进程会把下面的代码再跑一遍，无穷无尽地套娃。

    print("=== 实验 1：普通子进程（daemon 默认就是 False）===")
    p = Process(target=work, args=("普通", 3))
    p.start()
    print("  主进程：我的代码写完了，但得等它跑完")
    p.join()
    print("  主进程：它跑完了，我继续往下走")
    print()

    print("=== 实验 2：守护子进程（daemon=True）===")
    p = Process(target=work, args=("守护", 10))
    p.daemon = True        # 注意：这句必须在 start() 之前
    p.start()
    print("  主进程：我只等它 2 秒")
    time.sleep(2)
    print("  主进程：我结束了，它会被一起杀掉")

    # 程序退出后，你会发现它没能打到"第 10 次"，
    # 最后那句"我干完了"也永远看不到。


# ---------------------------------------------------------------------
# 记住两件事：
#   1. daemon 必须在 start() 之前设。设晚了会报错
#      AssertionError: process has already started
#   2. 守护进程里不能再开子进程，会报错
#      daemonic processes are not allowed to have children
#
# 什么时候用：主进程没了就没意义的附属活儿（日志上传、心跳上报）。
# 什么时候别用：必须干完的活儿（写文件、存数据库）——
#               它是被硬杀的，可能干到一半就没了。
# ---------------------------------------------------------------------
