import sys
import os
sys.path.append('..')
from utility.coroutine_queue import *
from datetime import datetime


class Logger:
    def __init__(self, file="./tmp.csv", log_error=True, log_debug=True, log_info=True):
        self.file = file
        self.queue = CoroutineQueue()
        self.queue.start()
        self.outs = dict()
        self.outs[self.file] = open(file, "w")
        self.log_switch = dict()
        self.log_switch['log_error'] = log_error
        self.log_switch['log_debug'] = log_debug
        self.log_switch['log_info'] = log_info

    def save_info(self, log_type, log_str):
        try:
            if self.log_switch[log_type]:
                # self.async_save_info(log_type, log_str)
                self.queue.post_task(self.async_save_info(log_type, log_str))
        except:
            exc_type, exc_obj, exc_tb = sys.exc_info()
            fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
            print(exc_type, fname, exc_tb.tb_lineno)
            print(log_type)
            print(log_str)

    # async def async_save_info(self, timestamp, order, oflist, datamanager, dfmap, custominfo, cflist):
    async def async_save_info(self, log_type, log_str):
        try:
            content = f'[{datetime.utcnow().strftime("%Y%m%d %H:%M:%S.%f")}][{log_type}]{str(log_str)}'
            self.outs[self.file].write(f'{content}\n')
            self.outs[self.file].flush()
        except:
            exc_type, exc_obj, exc_tb = sys.exc_info()
            fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
            print(exc_type, fname, exc_tb.tb_lineno)


