# version
import sys
VERSION = ''
with open('/inc/version.inc') as f:
    lines = f.readlines()
    VERSION = lines[0].split('=')[1].strip()
sys.path.append('/opt/version/'+VERSION)
sys.path.append('/opt/version/'+VERSION+'/python-libs')
sys.path.append('/opt/version/')
# import else
from utility.redisobj import *
from databox.pydatabox import DataBox
from datetime import datetime
from utility.coroutine_queue import *
import json
from utility.instrument_config import *

# context
class DataSaver:
    def __init__(self):
        now_time = datetime.utcnow()
        self.task_pool = CoroutineQueue()
        self.refresh_instruments_config_time = now_time
        self.dbp = REDISOBJ(ip='172.31.43.21', port=9379, passwd='refZa2KcTj$QjyXk')
        self.databox = DataBox(ip='172.31.28.54', port=9379, passwd='refZa2KcTj$QjyXk')

    # dbp
    def OnDBPData(self, channel, msg):
        try:
            # print(msg)
            event_time = datetime.utcnow()
            msg_dict = json.loads(msg)
            self.task_pool.post_task(self.on_dbp_data(channel, msg_dict, event_time))
        except:
            pass

    # async def on_dbp_data(self, channel, msg, event_time):
    #     pass
        # self.ctx.on_dbp_data(channel, msg, event_time)

    def OnMarketData(self, channel, msg):
        try:
            # print(msg)
            event_time = datetime.utcnow()
            msg_dict = json.loads(msg)
            self.task_pool.post_task(self.on_kline_data(channel, msg_dict, event_time))
        except:
            pass

    # async def on_kline_data(self, channel, msg, event_time):
    #     pass
        # self.ctx.on_dbp_data(channel, msg, event_time)

    def dbp_run(self):
        threading.Thread(target=self.subscribe_dbpdata, args=(self.dbp, ['DBPSNAPSHOT_1'])).start()

    def subscribe_dbpdata(self, dbp, channels):
        loop = asyncio.new_event_loop()
        loop.run_until_complete(dbp.subscribe_Msg(channels, self.OnDBPData))

    def data_run(self):
        threading.Thread(target=self.subscribe_dbpdata, args=(self.dbp, ['DBPSNAPSHOT_1'])).start()


    def data_run(self):
        pass
        channels = []
        # main
        # topics = self.ctx.market_date_topic
        # channels = list()
        # if self.ctx.dt_mgr.market_trade_params is not None:
        #     for instrument_key in self.ctx.dt_mgr.market_trade_params.keys():
        #         exchange_id = instrument_key.split('|')[0]
        #         instrument = instrument_key.split('|')[1]
        #         instrument_type = instrument_key.split('|')[2]
        #         topic = topics['trade']
        #         channels.append(f'{exchange_id}.{instrument_type}.{topic}.{instrument}')
        # if self.ctx.dt_mgr.market_depth_params is not None:
        #     for instrument_key in self.ctx.dt_mgr.market_depth_params.keys():
        #         exchange_id = instrument_key.split('|')[0]
        #         instrument = instrument_key.split('|')[1]
        #         instrument_type = instrument_key.split('|')[2]
        #         topic = topics['depth']
        #         channels.append(f'{exchange_id}.{instrument_type}.{topic}.{instrument}')
        # if self.ctx.dt_mgr.market_dkline_params is not None:
        #     for instrument_key in self.ctx.dt_mgr.market_dkline_params.keys():
        #         exchange_id = instrument_key.split('|')[0]
        #         instrument = instrument_key.split('|')[1]
        #         instrument_type = instrument_key.split('|')[2]
        #         topic = topics['dkline']
        #         channels.append(f'{exchange_id}.{instrument_type}.{topic}.{instrument}')
        # if self.ctx.dt_mgr.market_frate_params is not None:
        #     for instrument_key in self.ctx.dt_mgr.market_frate_params.keys():
        #         exchange_id = instrument_key.split('|')[0]
        #         instrument = instrument_key.split('|')[1]
        #         instrument_type = instrument_key.split('|')[2]
        #         topic = topics['frate']
        #         channels.append(f'{exchange_id}.{instrument_type}.{topic}.{instrument}')
        # print('sub_channels:--------------------------------------------------------------')
        # print(channels)
        self.ctx.data_channels = channels
        threading.Thread(target=self.subscribe_data, args=(self.databox, channels)).start()

    def subscribe_data(self, databox, channels):
        self.data_loop = asyncio.new_event_loop()
        self.data_loop.run_until_complete(databox.subscribe_md(channels, self.OnMarketData))


data_saver = DataSaver()
data_saver.dbp_run()
data_saver.data_run()


