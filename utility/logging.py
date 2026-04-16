import sys
import os
sys.path.append('..')
from utility.coroutine_queue import *
from datetime import datetime


class Logging:
    def __init__(self, file="./tmp.csv", log_switch=False):
        self.log_switch = log_switch
        self.file = file
        self.queue = CoroutineQueue()
        self.queue.start()
        self.outs = dict()
        self.outs[self.file] = open(file, "w")
        self.init_title = False

    def save_info(self, order, oflist, custominfo, cflist):
        try:
            # print('start save_info')
            if self.log_switch:
                self.queue.post_task(self.async_save_info(datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S.%f"), order, oflist, custominfo, cflist))
                # self.async_save_info(datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S.%f"), order, oflist, datamanager, dfmap, custominfo, cflist)
        except:
            exc_type, exc_obj, exc_tb = sys.exc_info()
            fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
            print(exc_type, fname, exc_tb.tb_lineno)

    async def async_save_info(self, timestamp, order, oflist, custominfo, cflist):
        if not self.init_title:
            self.init_title = True
            title = "timestamp"
            for field in oflist:
                title = f'{title},{field}'
            for field in cflist:
                title = f'{title},{field}'
            self.outs[self.file].write(f'{title}\n')
            self.outs[self.file].flush()
        content = timestamp
        for field in oflist:
            data = ""
            if hasattr(order, field):
                data = f'{getattr(order, field)}'
            data = data.replace(",", " ")
            content = f'{content},{data}'
        for field in cflist:
            data = ""
            if field in custominfo:
                data = custominfo[field]
            content = f'{content},{data}'
        self.outs[self.file].write(f'{content.replace("datetime.datetime", "")}\n')
        self.outs[self.file].flush()





