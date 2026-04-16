# version
import sys
VERSION = ''
with open('/inc/version.inc') as f:
    lines = f.readlines()
    VERSION = lines[0].split('=')[1].strip()
sys.path.append('/opt/version/'+VERSION)
sys.path.append('/opt/version/'+VERSION+'/python-libs')

# import else
from rich import print
from utility.redisobj import *
from datetime import datetime
from utility.coroutine_queue import *
import json
from utility.instrument_config import *
from utility.nanoobj import NANOOBJ
# 在v2版本基础上升级, 支持行情退订外, 同时支持多个trade_box的订阅


# context
class StrategyProcesser:
    def __init__(self, ctx):
        now_time = datetime.utcnow()
        print("--------init StrategyProcesser strat:--------")
        self.ctx = ctx
        self.task_pool = CoroutineQueue()
        self.refresh_instruments_config_time = now_time
        self.ctx.dbp = REDISOBJ(ip=ctx.dbp_ip, port=ctx.dbp_port, passwd=ctx.dbp_passwd)
        self.ctx.aec = REDISOBJ(ip=ctx.aec_ip, port=ctx.aec_port, passwd=ctx.aec_passwd)
        self.ctx.db = REDISOBJ(ip=ctx.db_ip, port=ctx.db_port, passwd=ctx.db_passwd)
        self.ctx.utrade = REDISOBJ(ip=ctx.utrade_ip, port=ctx.utrade_port, passwd=ctx.utrade_passwd)
        # self.nano_loop = asyncio.new_event_loop()
        self.ctx.nano = NANOOBJ(self.ctx.tcp, self.OnOrderTrade, self.OnPosition, self.OnBalance)
        self.ctx.init_finished = True
        print("--------init StrategyProcesser end.  -------- time_cost:" + str((datetime.utcnow() - now_time).total_seconds() * 1000) + " ms")

    # dbp
    def OnDBPData(self, channel, msg):
        try:
            # print(msg)
            event_time = datetime.utcnow()
            msg_dict = json.loads(msg)
            self.task_pool.post_task(self.on_dbp_data(channel, msg_dict, event_time))
        except:
            pass

    async def on_dbp_data(self, channel, msg, event_time):
        self.ctx.on_dbp_data(channel, msg, event_time)

    # db
    def OnDBData(self, channel, msg):
        try:
            # print(msg)
            event_time = datetime.utcnow()
            msg_dict = json.loads(msg)
            self.task_pool.post_task(self.on_db_data(channel, msg_dict, event_time))
        except:
            pass

    async def on_db_data(self, channel, msg, event_time):
        self.ctx.on_db_data(channel, msg, event_time)

    async def on_ordertrade(self, ordertrade):
        self.ctx.on_ordertrade(ordertrade)

    def OnOrderTrade(self, ordertrade):
        return
        self.task_pool.post_task(self.on_ordertrade(ordertrade))

    def OnPosition(self, position):
        self.task_pool.post_task(self.on_position(position))

    async def on_position(self, position):
        self.ctx.on_position(position)

    def OnBalance(self, balance):
        self.task_pool.post_task(self.on_balance(balance))

    async def on_balance(self, balance):
        print(f'on_balance: {balance}')
        self.ctx.on_balance(balance)

    # dbp
    def OnAEC(self, channel, msg):
        try:
            print(msg)
            event_time = datetime.utcnow()
            msg_dict = json.loads(msg)
            self.task_pool.post_task(self.on_aec(channel, msg_dict, event_time))
        except:
            pass

    async def on_aec(self, channel, msg, event_time):
        self.ctx.on_aec(channel, msg, event_time)

    # dbp
    def OnUTRADE(self, channel, msg):
        try:
            print(msg)
            event_time = datetime.utcnow()
            msg_dict = json.loads(msg)
            self.task_pool.post_task(self.on_utrade(channel, msg_dict, event_time))
        except:
            pass

    async def on_utrade(self, channel, msg, event_time):
        self.ctx.on_utrade(channel, msg, event_time)

    # timer process
    def OnTimer(self):
        while True:
            self.task_pool.post_task(self.on_timer())
            # 定期维护instruments_config
            now_time = datetime.utcnow()
            if (now_time - self.refresh_instruments_config_time).total_seconds() > 60 * 30:
                while not check_instruments_config(self.ctx.instruments_config, self.ctx.instrument_key_list):
                    self.ctx.instruments_config = get_instruments_config(self.ctx.instrument_key_list)
                self.refresh_instruments_config_time = now_time
            time.sleep(self.ctx.timer_set_seconds)

    async def on_timer(self):
        self.ctx.on_timer()

    def strategy_run(self):
        self.task_pool.start()

    def dbp_run(self):
        threading.Thread(target=self.subscribe_dbpdata, args=(self.ctx.dbp, ['DBPSNAPSHOT_1'])).start()

    def subscribe_dbpdata(self, dbp, channels):
        loop = asyncio.new_event_loop()
        loop.run_until_complete(dbp.subscribe_Msg(channels, self.OnDBPData))

    def db_run(self):
        channels = []
        for item in self.ctx.instrument_key_list:
            # if 'InstType_USDT_SWAP' in item and 'BINANCE' in item:
            #     type = 'SWAP'
            # else:
            #     type = 'InstType_USDT_SWAP'
            if 'InstType_USDT_SWAP' in item:
                type = 'SWAP'
            channels.append(f'{item.split(".")[0]}.{type}.KLINE_1m.{item.split(".")[2]}')
        threading.Thread(target=self.subscribe_dbdata, args=(self.ctx.db, channels)).start()

    def subscribe_dbdata(self, db, channels):
        loop = asyncio.new_event_loop()
        loop.run_until_complete(db.subscribe_Msg(channels, self.OnDBData))

    def aec_run(self):
        threading.Thread(target=self.subscribe_aec, args=(self.ctx.aec, [self.ctx.aec_sb_channel])).start()

    def subscribe_aec(self, aec, channels):
        loop = asyncio.new_event_loop()
        loop.run_until_complete(aec.subscribe_Msg(channels, self.OnAEC))

    def utrade_run(self):
        threading.Thread(target=self.subscribe_utrade, args=(self.ctx.utrade, [self.ctx.utrade_sb_channel])).start()

    def subscribe_utrade(self, utrade, channels):
        loop = asyncio.new_event_loop()
        loop.run_until_complete(utrade.subscribe_Msg(channels, self.OnUTRADE))

    def nano_run(self):
        threading.Thread(target=self.subscribe_nano).start()

    def subscribe_nano(self):
        loop = asyncio.new_event_loop()
        loop.run_until_complete(self.ctx.nano.handle_rcmd())

        # self.ctx.nano.run()
        # self.ctx.nano.loop.run_forever()

    # def dbp_run(self):
    #     threading.Thread(target=self.subscribe_dbpdata, args=(self.ctx.dbp, ['DBPSNAPSHOT_1'])).start()
    #
    # def subscribe_dbpdata(self, dbp, channels):
    #     self.data_loop = asyncio.new_event_loop()
    #     self.data_loop.run_until_complete(dbp.subscribe_Msg(channels, self.OnDBPData))

    def timer_run(self):
        if True:
            threading.Timer(self.ctx.timer_set_seconds, self.OnTimer).start()


