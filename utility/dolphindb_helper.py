from typing import Dict, List
import time
from datetime import datetime
from datetime import timedelta
import numpy as np
import pandas as pd
import dolphindb as ddb
import sys


class DolphindbDatabase:
    # settings = {"database.user": "admin",
    #             "database.password": "123456",
    #             # "database.host": "localhost",
    #             # "database.port": 51888
    #             "database.host": "18.177.217.165",
    #             "database.port": 38914
    #             }

    # DB = DolphindbDatabase(settings)
    # start = datetime(2023, 2, 6, 2, 31, 0)
    # end = datetime(2023, 2, 6, 2, 31, 58)
    # # res = DB.load_tick_data("BTC-USDT", Exchange.BYBIT, start, end)
    # res = DB.load_legs_data("BTC-USDT", Exchange.BINANCE, Exchange.OKX, start, end)
    # print(res)
    def __init__(self, settings: Dict):
        self.user: str = settings["database.user"]
        self.password: str = settings["database.password"]
        self.host: str = settings["database.host"]
        self.port: int = settings["database.port"]

        self.db_balance_path: str = "dfs://balance"
        self.db_depth1_path: str = "dfs://depth1"
        self.db_order_trade_path: str = "dfs://ordertrade"
        self.db_position_path: str = "dfs://position"
        self.db_trades_path: str = "dfs://trades"
        self.db_spreads_path: str = "dfs://dbpsnapshot"
        self.db_kline_path: str = "dfs://kline"
        self.session = None
        self.pool = None

        # 连接数据库
        # self.session = ddb.session()
        # self.session.connect(self.host, self.port, self.user, self.password)

        # 创建连接池
        # self.pool = ddb.DBConnectionPool(self.host, self.port, 1, self.user, self.password)

    def load_spread(self, pair_instrument_key_list, start: datetime, end: datetime):
        self.session = ddb.session()
        self.session.connect(self.host, self.port, self.user, self.password)
        # 转成timestamp格式
        # start = datetime.utcnow() - timedelta(hours=12)
        start = np.datetime64(start)
        start: str = str(start).replace("-", ".")
        end = np.datetime64(end)
        end: str = str(end).replace("-", ".")
        # a = int(time.time() * 1e6)
        table = self.session.loadTable(tableName="dbpsnapshot", dbPath=self.db_spreads_path)
        if len(pair_instrument_key_list) > 0:
            topic_str = '("' + '","'.join(pair_instrument_key_list) + '")'
            # df: pd.DataFrame = (
            #     table.select(f'topic, generateTs, spreadBidAsk, spreadBidBid, spreadAskBid, spreadAskAsk, activeFundingRate, passiveFundingRate')
            #         .where(f'topic in {topic_str}')
            #         .where(f'generateTs>={start}')
            #         .where(f'generateTs<={end}')
            #         .groupby('topic')
            #         .toDF()
            # )
            df: pd.DataFrame = (
                # table.select(f'topic, generateTsSys, spreadBidAsk, spreadBidBid, spreadAskBid, spreadAskAsk, spreadBidAskTema, spreadBidBidTema, spreadAskBidTema, spreadAskAskTema, activeFundingRate, passiveFundingRate')
                table.select(f'topic, generateTsSys, spreadBidAsk, spreadBidBid, spreadAskBid, spreadAskAsk, spreadBidAskTema, spreadBidBidTema, spreadAskBidTema, spreadAskAskTema, activeFundingRate, passiveFundingRate, activeBidVolume, activeAskVolume, passiveBidVolume, passiveAskVolume')
                    .where(f'topic in {topic_str}')
                    .where(f'generateTsSys>={start}')
                    .where(f'generateTsSys<={end}')
                    .toDF()
            )
        else:
            df: pd.DataFrame = (
                # table.select(f'topic, generateTsSys, spreadBidAsk, spreadBidBid, spreadAskBid, spreadAskAsk, spreadBidAskTema, spreadBidBidTema, spreadAskBidTema, spreadAskAskTema, activeFundingRate, passiveFundingRate')
                table.select(f'topic, generateTsSys, spreadBidAsk, spreadBidBid, spreadAskBid, spreadAskAsk, spreadBidAskTema, spreadBidBidTema, spreadAskBidTema, spreadAskAskTema, activeFundingRate, passiveFundingRate, activeBidVolume, activeAskVolume, passiveBidVolume, passiveAskVolume')
                    .where(f'generateTsSys>={start}')
                    .where(f'generateTsSys<={end}')
                    .toDF()
            )
        # df.columns = ['topic', 'generateTs', 'spreadBidAsk', 'spreadBidBid', 'spreadAskBid', 'spreadAskAsk', 'spreadBidAskTema', 'spreadBidBidTema', 'spreadAskBidTema', 'spreadAskAskTema', 'activeFundingRate', 'passiveFundingRate']
        df.columns = ['topic', 'generateTs', 'spreadBidAsk', 'spreadBidBid', 'spreadAskBid', 'spreadAskAsk',
                      'spreadBidAskTema', 'spreadBidBidTema', 'spreadAskBidTema', 'spreadAskAskTema',
                      'activeFundingRate', 'passiveFundingRate', 'activeBidVolume', 'activeAskVolume',
                      'passiveBidVolume', 'passiveAskVolume']
        df.set_index("topic", inplace=True, drop=True)
        df.index.name = 'pair_instrument_key'
        self.clear_cache()
        self.session.close()
        return df

    def load_kline(self, instrument_key_list, exch_id_list, inst_type_list, inst_id_list, start: datetime, end: datetime):
        self.session = ddb.session()
        self.session.connect(self.host, self.port, self.user, self.password)
        start = np.datetime64(start)
        start: str = str(start).replace("-", ".")
        end = np.datetime64(end)
        end: str = str(end).replace("-", ".")
        exch_id_str = '("' + '","'.join(exch_id_list) + '")'
        inst_type_str = '("' + '","'.join(inst_type_list) + '")'
        inst_id_str = '("' + '","'.join(inst_id_list) + '")'
        table = self.session.loadTable(tableName="kline", dbPath=self.db_kline_path)
        df: pd.DataFrame = (
            table.select(f'exchId, instType, instId, ts, isFinished, totalVolume, totalAmount, avgPrice, closePrice')
                .where(f'exchId in {exch_id_str}')
                .where(f'instType in {inst_type_str}')
                .where(f'instId in {inst_id_str}')
                .where(f'isFinished = true')
                .where(f'ts>={start}')
                .where(f'ts<={end}')
                .toDF()
        )
        # 合并instrument_key
        df["instrument_key"] = df["exchId"].map(str) + '.' + df["instType"] + '.' + df["instId"]
        df.set_index("instrument_key", inplace=True, drop=True)
        df = df[df.index.isin(instrument_key_list)]
        self.clear_cache()
        self.session.close()
        return df

    def clear_cache(self):
        self.session.clearAllCache()