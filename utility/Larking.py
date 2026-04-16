import sys
import os
sys.path.append('..')
from utility.coroutine_queue import *
from datetime import datetime
import threading
import requests


class Larking:
    def __init__(self, boturl=""):
        # print("Larking initialize", threading.get_ident())
        self.boturl = boturl
        self.queue = CoroutineQueue()
        self.queue.start()
        self.init_title = False

    def post_lark(self, msg):
        try:
            # print('start post_lark', threading.get_ident())
            self.queue.post_task(self.async_post_lark(msg))
            # self.async_save_info(datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S.%f"), order, oflist, datamanager, dfmap, custominfo, cflist)
        except:
            exc_type, exc_obj, exc_tb = sys.exc_info()
            fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
            print(exc_type, fname, exc_tb.tb_lineno)

    def post_lark_pure(self, msg):
        try:
            # print('start post_lark', threading.get_ident())
            msg = {"msg_type": "text",
                   "content": {
                       "text": msg
                   }}
            self.queue.post_task(self.async_post_lark(msg))
            # self.async_save_info(datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S.%f"), order, oflist, datamanager, dfmap, custominfo, cflist)
        except:
            exc_type, exc_obj, exc_tb = sys.exc_info()
            fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
            print(exc_type, fname, exc_tb.tb_lineno)

    # async def async_save_info(self, timestamp, order, oflist, datamanager, dfmap, custominfo, cflist):
    async def async_post_lark(self, msg):
        # print('start async_post_lark', threading.get_ident())
        try:
            response = requests.post(self.boturl, timeout=5, headers={"Content-Type": "application/json"}, json=msg)
        except:
            exc_type, exc_obj, exc_tb = sys.exc_info()
            fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
            print(exc_type, fname, exc_tb.tb_lineno)




