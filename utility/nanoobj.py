import sys
VERSION=''
with open('/inc/version.inc') as f:
    lines = f.readlines()
    VERSION = lines[0].split('=')[1].strip()
sys.path.append('/opt/version/'+VERSION)
sys.path.append('/opt/version/'+VERSION+'/python-libs')
import asyncio
import time
# from time_util import TimeUtil, timeit#测量函数耗时
import traceback
from data_struct import ExchangeType, InstType, CommandType, OrderType, OffsetFlag, Direction, OrderStatus, ApiSource
from constant import ExchangeTypeEnumStrConvertMap, InstTypeEnumStrConvertMap, OffsetFlagEnumStrConvertMap, OrderStatusEnumStrConvertMap,\
    DirectionEnumStrConvertMap,ApiSourceEnumStrConvertMap, OrderTypeEnumStrConvertMap
from command_helper import TradeClient
import orjson
import signal
from nanomsg_util import NanomsgSuber
from object import Position, Balance, OrderTrade

# class NANOOBJ:
#     def __init__(self, my_on_position, my_on_balance):
#         self.__init_trade_config()
#         self.on_position = my_on_position
#         self.on_balance = my_on_balance
#         self.__rcmdUrl = self.tradeConfig["OMS"]["OMS2UtradeRCommandFieldRPC"]
#         self.nanomsgClient = NanomsgSuber(self.__rcmdUrl)
#
#     def __init_trade_config(self):
#         try:
#             with open("/inc/trade_config.json") as f:
#                 configStr = f.read()
#                 self.tradeConfig = orjson.loads(configStr)
#                 self.__tcmdUrl = self.tradeConfig["OMS"]["Utrade2OMSTCommandFieldRPC"]
#                 self.__rcmdUrl = self.tradeConfig["OMS"]["OMS2UtradeRCommandFieldRPC"]
#         except Exception as e:
#             traceback.print_exc()
#
#     async def __handle_rcmd(self):
#         suberSock = self.nanomsgClient.get_suber()
#         while True:
#             try:
#                 msg = await suberSock.arecv_msg()
#                 try:
#                     rcmd = orjson.loads(msg.bytes.decode())
#                     pok, position = TradeClient.convert_rcmd_2_position(rcmd)
#                     if pok:
#                         self.on_position(position)
#                         continue
#                     bok, balance = TradeClient.convert_rcmd_2_balance(rcmd)
#                     if bok:
#                         self.on_balance(balance)
#                         continue
#                 except Exception as e:
#                     traceback.print_exc()
#             except Exception as e:
#                 traceback.print_exc()

# def on_ordertrade(ordertrade:OrderTrade):
#     print(ordertrade)
#
# def on_position(position:Position):
#     print(position)
#
# def on_balance(balance:Balance):
#     print(balance)


class NANOOBJ:
    def __init__(self, tcp, on_ordertrade, on_position, on_balance) -> None:
        self.on_ordertrade = on_ordertrade
        self.on_position = on_position
        self.on_balance = on_balance
        ##这个地址是交易系统广播的ip，联系开发人员获取,请使用内网ip
        ##"tcp://172.31.43.21:7777"
        self.nanomsgClient = NanomsgSuber(tcp)
        # self.loop = loop

    # def run(self):
    #     try:
    #         #OMS回报
    #         self.loop.create_task(self.__handle_rcmd())
    #         #放飞
    #         # self.loop.run_forever()
    #     except Exception as e:
    #         traceback.print_exc()
    #         # self.logger.error(traceback.format_exc())

    async def handle_rcmd(self):
        suberSock = self.nanomsgClient.get_suber()
        while True:
            try:
                msg = await suberSock.arecv_msg()
                try:
                    rcmd = orjson.loads(msg.bytes.decode())
                    otok, orderTrade = TradeClient.convert_rcmd_2_ordertrade(rcmd)
                    if otok:
                        self.on_ordertrade(orderTrade)
                        continue
                    pok, position = TradeClient.convert_rcmd_2_position(rcmd)
                    if pok:
                        self.on_position(position)
                        continue
                    bok, balance = TradeClient.convert_rcmd_2_balance(rcmd)
                    if bok:
                        self.on_balance(balance)
                        continue
                except Exception as e:
                    traceback.print_exc()
            except Exception as e:
                traceback.print_exc()


# if __name__ == '__main__':
#     rclient = RCMDOBJ("tcp://172.31.43.21:7777", on_ordertrade, on_position, on_balance)
#     rclient.run()
#     while True:
#         time.sleep(10000)
