import sys
import json
import random
from datetime import datetime
from datetime import timedelta
sys.path.append('../..')
from utility.Larking import *
from utility.instrument_config import *
from utility.logger import *
from utility.logging import *
# from utility.dolphindb_helper import *
from utility.coroutine_queue import *


def ctx_init(ctx):
    now_time = datetime.utcnow()
    # 配置消息机器人
    # scc_reporter
    # ctx.boturl = 'https://open.larksuite.com/open-apis/bot/v2/hook/3bb35545-2c51-4564-b598-5bcce7f2bb6c'
    ctx.boturl = 'https://open.larksuite.com/open-apis/bot/v2/hook/69022da6-fdf0-4f12-b2a3-18c739e64a5d'

    ctx.larking = Larking(ctx.boturl)
    # scc_stats_reporter
    # ctx.boturl_1 = 'https://open.larksuite.com/open-apis/bot/v2/hook/6389da13-a97f-44fd-966e-a15ba15e21bb'
    ctx.boturl_1 = 'https://open.larksuite.com/open-apis/bot/v2/hook/68766955-6655-43cf-80f3-2b7f206b1ec5'
    ctx.stats_larking = Larking(ctx.boturl_1)
    # 订单编号
    ctx.algo_order_id = 1
    # ontimer时间间隔, 单位秒
    ctx.timer_set_seconds = 2.5
    # DBP订阅
    # ctx.dbp_ip = '172.31.43.21'
    # ctx.dbp_ip = '172.31.43.30'
    ctx.dbp_ip = '127.0.0.1'
    ctx.dbp_port = 9379
    ctx.dbp_passwd = 'refZa2KcTj$QjyXk'
    ctx.db_ip = '127.0.0.1'
    ctx.db_port = 9379
    ctx.db_passwd = 'refZa2KcTj$QjyXk'
    # aec订阅
    # ctx.aec_name = 'aec_sss'
    # ctx.aec_ip = '172.31.44.187'
    ctx.aec_name = 'aec_bn_gt'
    ctx.aec_ip = '127.0.0.1'
    ctx.aec_port = 9379
    ctx.aec_passwd = 'refZa2KcTj$QjyXk'
    ctx.aec_pb_channel = 'SCC2AECChannel'
    ctx.aec_sb_channel = 'AEC2SCCChannel'
    # utrade订阅
    # ctx.utrade_ip = '172.31.44.187'
    ctx.utrade_ip = '127.0.0.1'
    ctx.utrade_port = 9379
    ctx.utrade_passwd = 'refZa2KcTj$QjyXk'
    ctx.utrade_sb_channel = 'Utrade2SCCChannel'
    # position and balance订阅
    # ctx.tcp = "tcp://172.31.43.30:7777"
    ctx.tcp = "tcp://127.0.0.1:7777"
    # ctx.tcp = "tcp://127.0.0.1:7777"

    # 生成instrument_key_list-------------------------------------------------------------------------
    ctx.instrument_key_list = []
    for pair_instrument_key in ctx.pair_instrument_key_list:
        if pair_instrument_key.split('|')[0] not in ctx.instrument_key_list:
            ctx.instrument_key_list.append(pair_instrument_key.split('|')[0])
        if pair_instrument_key.split('|')[1] not in ctx.instrument_key_list:
            ctx.instrument_key_list.append(pair_instrument_key.split('|')[1])

    # 用于dolphin查询-------------------------------------------------------------------------
    ctx.exch_id_list = []
    ctx.inst_type_list = []
    ctx.inst_id_list = []
    for instrument_key in ctx.instrument_key_list:
        instrument_key_split = instrument_key.split('.')
        if instrument_key_split[0] not in ctx.exch_id_list:
            ctx.exch_id_list.append(instrument_key_split[0])
        if instrument_key_split[1] not in ctx.inst_type_list:
            ctx.inst_type_list.append(instrument_key_split[1])
        if instrument_key_split[2] not in ctx.inst_id_list:
            ctx.inst_id_list.append(instrument_key_split[2])

    # 交易对信息-------------------------------------------------------------------------
    ctx.instruments_config = None
    while not check_instruments_config(ctx.instruments_config, ctx.instrument_key_list):
        ctx.instruments_config = get_instruments_config(ctx.instrument_key_list)

    # 开关与标记-------------------------------------------------------------------------
    ctx.run_switch = True
    ctx.error_params_set = False
    ctx.init_finished = False
    ctx.error_flag = False
    ctx.stop_switch = False

    # 配置策略log参数-------------------------------------------------------------------------
    ctx.log_file_name = f"./log/{ctx.strategy_name}_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}.csv"
    ctx.logger = Logger(ctx.log_file_name, log_error=True, log_debug=False, log_info=True)
    ctx.logger.save_info('log_info', f'{ctx.strategy_name} start at {datetime.utcnow().strftime("%Y%m%d_%H%M%S")}')
    ctx.logging_file_name = f"./algo_order/{ctx.strategy_name}_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}.csv"
    ctx.logging = Logging(ctx.logging_file_name, log_switch=True)
    ctx.oflist = ['strategyOrderId',
                  'pairInstrumentKey',
                  'systemOrderId',
                  'updateTime',
                  'orderStatus',
                  'pairTotalVolume',
                  'pairActiveTotalPrice',
                  'pairPassiveTotalPrice',
                  'profitSwitch',
                  'profitPct',
                  'ttTargetVolume',
                  'mtTargetVolume',
                  'ttOLSwitch',
                  'ttOSSwitch',
                  'mtOLSwitch',
                  'mtOSSwitch',
                  'ttOLStartSpread',
                  'ttOLEndSpread',
                  'ttOLStartVolume',
                  'ttOLEndVolume',
                  'ttCLStartSpread',
                  'ttCLEndSpread',
                  'ttCLStartVolume',
                  'ttCLEndVolume',
                  'ttOSStartSpread',
                  'ttOSEndSpread',
                  'ttOSStartVolume',
                  'ttOSEndVolume',
                  'ttCSStartSpread',
                  'ttCSEndSpread',
                  'ttCSStartVolume',
                  'ttCSEndVolume',
                  'mtOLStartSpread',
                  'mtOLEndSpread',
                  'mtOLStartVolume',
                  'mtOLEndVolume',
                  'mtCLStartSpread',
                  'mtCLEndSpread',
                  'mtCLStartVolume',
                  'mtCLEndVolume',
                  'mtOSStartSpread',
                  'mtOSEndSpread',
                  'mtOSStartVolume',
                  'mtOSEndVolume',
                  'mtCSStartSpread',
                  'mtCSEndSpread',
                  'mtCSStartVolume',
                  'mtCSEndVolume',
                  ]
    ctx.cflist = ['spreadBidAsk', 'spreadBidBid',
                  'spreadAskBid', 'spreadAskAsk',
                  'spreadBidAskTema', 'spreadBidBidTema',
                  'spreadAskBidTema', 'spreadAskAskTema',
                  'activeFundingRate', 'passiveFundingRate']
    # 时间配置-------------------------------------------------------------------------
    ctx.last_load_pair_info_time = datetime.utcnow()
    ctx.last_read_time = datetime.utcnow()
    ctx.last_larking_time = datetime.utcnow() - timedelta(hours=1)
    ctx.last_funding_larking_time = datetime.utcnow() - timedelta(hours=1)
    ctx.stop_switch_file = f'./stop_switch/{ctx.strategy_name}_stop_switch.info'
    # 一些map
    ctx.instTypeMap = {1: 'SPOT',
                   2: 'MARGIN',
                   3: 'SWAP',
                   4: 'FUTURES',
                   5: 'OPTION',
                   6: 'InstType_SPOT',
                   7: 'InstType_MARGIN',
                   8: 'InstType_USDT_SWAP',
                   9: 'InstType_BTC_SWAP',
                   10: 'InstType_BUSD_SWAP',
                   11: 'InstType_C_SWAP',
                   12: 'InstType_USDT_FUTURES',
                   13: 'InstType_BTC_FUTURES',
                   14: 'InstType_C_FUTURES',
                   15: 'InstType_OPTION',
                   }

    ctx.exchTypeMap = {1: 'OKX',
                       2: 'BINANCE',
                       3: 'FTX',
                       4: 'XT',
                       5: 'BYBIT',
                       6: 'COINBASE',
                       7: 'HUOBI',
                       8: 'GATEIO',
                       9: 'ZB',
                       10: 'MEXC',
                       11: 'DERIBIT',
                       12: 'KUCOIN',
                       }

    ctx.last_update_spread_df_time = now_time
    ctx.temp_dbp_data_list = []
    ctx.temp_db_data_list = []
    # 截面数据, 一直存储着最新的spread
    ctx.last_spread = {}
    ctx.last_update_last_spread_df_time = now_time