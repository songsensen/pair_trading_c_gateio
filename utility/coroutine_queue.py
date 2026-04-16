'''
协程任务队列的作用：提供一个永不停歇的任务轮询队列，可以一直把任务抛进来运行
'''
import threading
import logging
import asyncio


# 协程任务队列
class CoroutineQueue(threading.Thread):
    def __init__(self):
        threading.Thread.__init__(self)
        # 以守护形式运行
        self.setDaemon(True)
        # 将 loop 设定进来
        self.loop = asyncio.new_event_loop()

    # 线程自动触发调用
    def run(self):
        logging.debug("[{}] start subthread-id: {}".format(self.__class__.__name__, self.ident))
        # 设定事件loop对象
        asyncio.set_event_loop(self.loop)
        # 一直运行
        self.loop.run_forever()

    # 递交任务到任务队列
    def post_task(self, call_obj):
        try:
            asyncio.run_coroutine_threadsafe(call_obj, self.loop)
        except:
            pass

