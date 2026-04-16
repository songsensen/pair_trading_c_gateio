#coding=utf-8

if True:
    import sys
    sys.path.append('../..')
    import signal
    from datetime import datetime
    from datetime import timedelta
    from utility.logger import *
    from utility.quant_utility import *
    from strategy_processer_cc import StrategyProcesser
    from utility.strategy_helper import *
    from utility.algo_order_manager import *
    from utility.algo_order_operator import *
    from utility.instrument_config import *
    from utility.account_manager import *
    from utility.algo_data_struct import *
    # from utility.dolphindb_helper import *
    from utility.Larking import *
    from utility.init_helper import *
    from utility.data_helper import *
    from utility.pair_info_manager import *
    from utility.report_helper import *
    from utility.special_rest import *
    from utility.mysql_rest import *
    import pandas as pd


class CONTEXT:
    def __init__(self):
        try:
            # ******************************无需修改******************************
            now_time = datetime.utcnow()
            self.strategy_name = os.path.basename(__file__).split('.')[0]  # 策略名
            init_stop_file(self.strategy_name)
            # ******************************考虑写入策略配置文件******************************
            # 拟交易对子
            self.base_asset = 'USDT'
            # dolphin对象
            # self.dolphinobj = DolphindbDatabase(settings={"database.user": "admin",
            #                                              "database.password": "refZa2KcTj$QjyXk",
            #                                              "database.host": "43.206.29.240",
            #                                              "database.port": 51888
            #                                              })
            # ******************************无需修改******************************
            # temp_spread_df = self.dolphinobj.load_spread([], now_time - timedelta(minutes=60), now_time)
            # self.pair_instrument_key_list = [item for item in list(temp_spread_df.index.unique()) if item.split('.')[0] == 'BYBIT' and item.split('|')[1].split('.')[0] == 'BINANCE']
            # self.pair_instrument_key_list = [item for item in list(temp_spread_df.index.unique()) if item.split('.')[0] == 'BYBIT']
            # instrument_key_list = ["BTC-USDT", "ETH-USDT", "DOGE-USDT"]
            instrument_key_list = ["ALGO-USDT",
                                    "IOTX-USDT",
                                    "KEY-USDT",
                                    "APE-USDT",
                                    "CKB-USDT",
                                    "BEL-USDT",
                                    "JOE-USDT",
                                    "STX-USDT",
                                    "BTC-USDT",
                                    "LIT-USDT",
                                    "C98-USDT",
                                    "MAV-USDT",
                                    "GMT-USDT",
                                    "USDC-USDT",
                                    "KNC-USDT",
                                    "LRC-USDT",
                                    "FLOW-USDT",
                                    "ZRX-USDT",
                                    "GRT-USDT",
                                    "OXT-USDT",
                                    "AR-USDT",
                                    "RNDR-USDT",
                                    "SAND-USDT",
                                    "EOS-USDT",
                                    "LINA-USDT",
                                    "UNI-USDT",
                                    "COTI-USDT",
                                    "STG-USDT",
                                    "DOT-USDT",
                                    "ETH-USDT",
                                    "DOGE-USDT",
                                    "ZIL-USDT",
                                    "VET-USDT",
                                    "TRX-USDT",
                                    "JASMY-USDT",
                                    "CVX-USDT",
                                    "SNX-USDT",
                                    "DASH-USDT",
                                    "ALPHA-USDT",
                                    "BLUR-USDT",
                                    "GMX-USDT",
                                    "CFX-USDT",
                                    "COMP-USDT",
                                    "FIL-USDT",
                                    "DGB-USDT",
                                    "OGN-USDT",
                                    "PERP-USDT",
                                    "TOMO-USDT",
                                    "XVS-USDT",
                                    "SXP-USDT",
                                    "MTL-USDT",
                                    "ARKM-USDT",
                                    "CRV-USDT",
                                    "OCEAN-USDT",
                                    "ANKR-USDT",
                                    "YFI-USDT",
                                    "AGLD-USDT",
                                    "MANA-USDT",
                                    "NMR-USDT",
                                    "AAVE-USDT",
                                    "MAGIC-USDT",
                                    "ICP-USDT",
                                    "PHB-USDT",
                                    "FTM-USDT",
                                    "KAVA-USDT",
                                    "SKL-USDT",
                                    "PENDLE-USDT",
                                    "INJ-USDT",
                                    "BAT-USDT",
                                    "WAVES-USDT",
                                    "ENJ-USDT",
                                    "MATIC-USDT",
                                    "BLZ-USDT",
                                    "XLM-USDT",
                                    "FLM-USDT",
                                    "LTC-USDT",
                                    "ENS-USDT",
                                    "ADA-USDT",
                                    "RAY-USDT",
                                    "YGG-USDT",
                                    "1INCH-USDT",
                                    "BNB-USDT",
                                    "ONT-USDT",
                                    "XRP-USDT",
                                    "EDU-USDT",
                                    "SRM-USDT",
                                    "NKN-USDT",
                                    "ANT-USDT",
                                    "CVC-USDT",
                                    "HBAR-USDT",
                                    "CTSI-USDT",
                                    "ATOM-USDT",
                                    "AUDIO-USDT",
                                    "CYBER-USDT",
                                    "RDNT-USDT",
                                    "MKR-USDT",
                                    "RSR-USDT",
                                    "BNX-USDT",
                                    "SUSHI-USDT",
                                    "HFT-USDT",
                                    "IMX-USDT",
                                    "IOST-USDT",
                                    "TRU-USDT",
                                    "BTS-USDT",
                                    "AMB-USDT",
                                    "HIGH-USDT",
                                    "SUI-USDT",
                                    "SC-USDT",
                                    "ROSE-USDT",
                                    "ICX-USDT",
                                    "XMR-USDT",
                                    "REN-USDT",
                                    "RUNE-USDT",
                                    "BCH-USDT",
                                    "WOO-USDT",
                                    "AXS-USDT",
                                    "ARPA-USDT",
                                    "CELR-USDT",
                                    "FTT-USDT",
                                    "ETC-USDT",
                                    "LPT-USDT",
                                    "REEF-USDT",
                                    "XTZ-USDT",
                                    "MASK-USDT",
                                    "LDO-USDT",
                                    "QTUM-USDT",
                                    "DYDX-USDT",
                                    "CHZ-USDT",
                                    "KLAY-USDT",
                                    "KSM-USDT",
                                    "QNT-USDT",
                                    "ALICE-USDT",
                                    "ZEN-USDT",
                                    "WLD-USDT",
                                    "ARB-USDT",
                                    "GALA-USDT",
                                    "AVAX-USDT",
                                    "MINA-USDT",
                                    "XVG-USDT",
                                    "MDT-USDT",
                                    "BAND-USDT",
                                    "ID-USDT",
                                    "GAL-USDT",
                                    "APT-USDT",
                                    "THETA-USDT",
                                    "RAD-USDT",
                                    "ONE-USDT",
                                    "UNFI-USDT",
                                    "CELO-USDT",
                                    "ACH-USDT",
                                    "BNT-USDT",
                                    "ASTR-USDT",
                                    "NEAR-USDT",
                                    "AGIX-USDT",
                                    "API3-USDT",
                                    "HOOK-USDT",
                                    "BAKE-USDT",
                                    "LQTY-USDT",
                                    "EGLD-USDT",
                                    "STORJ-USDT",
                                    "SEI-USDT",
                                    "OMG-USDT",
                                    "SSV-USDT",
                                    "ZEC-USDT",
                                    "RVN-USDT",
                                    "FET-USDT",
                                    "SOL-USDT",
                                    "PEOPLE-USDT",
                                    "LINK-USDT",
                                    "OP-USDT",
                                    "ARK-USDT",
                                    "HIFI-USDT",
                                    "FRONT-USDT",
                                    "GLMR-USDT",
                                    "BICO-USDT",
                                    "LOOM-USDT",
                                    "STRAX-USDT",
                                    "BIGTIME-USDT",
                                    ]
            exchange1 = 'GATEIO'
            exchange2 = 'BINANCE'
            inst1 = 'InstType_USDT_SWAP'
            inst2 = 'InstType_USDT_SWAP'
            self.pair_instrument_key_list = []
            for item in instrument_key_list:
                self.pair_instrument_key_list.append(f'{exchange1}.InstType_USDT_SWAP.{item}|{exchange2}.InstType_USDT_SWAP.{item}')
            # ******************************策略参数, 人工配置******************************
            self.continue_flag = True   # 是否继续交易
            self.strategy_match = False  # 模拟撮合开关
            self.start_algo_order = False  # 开始计算算法单开关, 无需修改默认为False
            self.reset_volume_flag = True  # 管理更多资金时才需要设为True, 其他时候建议手动调整
            self.activeOrderType = OrderType.OrderType_LIMIT
            self.passiveOrderType = OrderType.OrderType_LIMIT
            self.targetSpreadType = TargetSpreadPrice.TargetSpreadPrice_NOW_MEAN
            self.total_amount = 100000  # 策略配置资金, 目前未使用
            self.max_position_value = 100000  # 主动腿单边资金量usdt
            self.just_close_flag = False  # 当持仓市值大于最大持仓市值或者主动腿被动腿有一边杠杆大于配置水平时停止开仓
            self.max_amount = 20000  # 单个对子最大持仓金额
            self.target_amount = 750  # 单个报单目标金额
            self.leverage = 1.9
            self.quantile_up = 0.92  # 价差上分位数
            self.quantile_dn = 1 - self.quantile_up  # 价差下分位数
            self.min_spread_span_org = 0.0002  # 分为数差值,在可以锁定的分位数价差大于目标值才会做这个对子
            self.min_spread_span = self.min_spread_span_org
            self.tt_add_percent = 0.0003  # 双taker额外的价差要求
            self.max_algo_orders = 12  # 最大可以分发的算法单数量
            self.max_same_instrument_orders = 1  # 同样一个instrumentKey上的最多算法单
            self.activePriceTakerPct = 0  # 主动腿taker超价百分比
            self.activePriceMakerPct = 0  # 主动腿maker超价百分比
            self.activeAccountId ='rad_ltp_gt_220_hf_trade'  # 主动腿账号
            self.activeDriveType = DriveType.DriveType_BOTH
            self.passivePriceTakerPct = 0.03  # 被动腿taker超价百分比
            self.passivePriceMakerPct = 0  # 被动腿maker超价百分比
            self.passiveAccountId = 'rad_ltp_bn_470_hf_trade'  # 被动腿账号
            self.passiveDriveType = DriveType.DriveType_BOTH
            self.passiveVolumePct = 0.6  # 主动腿报单大小占被动腿对应盘口的比例
            self.min_profit_target_org = 0.00035  # 当前报单利润要求
            self.min_profit_target = self.min_profit_target_org
            self.modify_timespan = 60  # 多久调整一次参数
            self.modify_shift_pct = 0.0002  # 移仓平仓是愿意放弃的利润
            self.profitSwitch = True  # 平仓是否需要保证盈利
            self.openProfitPct_org = 0.00035  # 当前报单利润要求
            self.openProfitPct = self.openProfitPct_org  # 开仓期望利润,在计算期望锁定的价差时使用
            self.profitPct = 0.0002  # 平仓期望利润,algo_order属性,可调整
            self.profitShiftPct = 0.001  # 资源满时移仓要求期望利润差异
            self.spread_adj_pct = 0.8  # 对于分位数的调节百分比, 如果分位数偏离0越远, 则越不能期望spread回到分位数。这个设置在spread扩张时容易提早入场,在spread收缩时有更多的开平机会
            self.open_max_fundingrate = 0.002
            # 费率与滑点
            # test
            # self.activeMakerFeeRate = 0.0000
            # self.activeTakerFeeRate = 0.0000
            # self.passiveMakerFeeRate = 0
            # self.passiveTakerFeeRate = 0.0000
            # self.basic_slippage = 0.0000

            self.activeMakerFeeRate = -0.00015
            self.activeTakerFeeRate = 0.0002
            self.passiveMakerFeeRate = 0.00002
            self.passiveTakerFeeRate = 0.0002
            self.basic_slippage = 0.00025
            self.min_spread_target = 0
            self.slippage_pct_minmove = 1  # 按照最小变价计算的滑点比例
            # 不常用参数
            self.instrument_daily_amount = 500000  # 最小日期望成交额
            self.algo_order_cancel_time = 150  # 秒, 多久没有交易机会则进行撤单
            self.maxMTOrderSize = 1
            self.maxTTOrderSize = 1
            self.activeMakerCancelOrderTime = 1000000 * 10
            self.activeTakerCancelOrderTime = 1000000
            self.passiveMakerCancelOrderTime = 30000000
            self.passiveTakerCancelOrderTime = 1000000
            self.activePassiveCancelOrderPct = 0.0001
            self.activeMakerCancelOrderPct = 0.0003
            self.activeTakerCancelOrderPct = 0.0003
            self.passiveMakerCancelOrderPct = 0.0003
            self.passiveTakerCancelOrderPct = 0.0003
            self.activePriceTickFlag = False
            self.activePriceTickNum = 0
            self.passivePriceTickFlag = False
            self.passivePriceTickNum = 0
            self.total_pnl = 0
            self.float_pnl = 0
            self.max_close_pnl = 0
            # ******************************无需修改******************************
            ctx_init(self)
            self.account_list = ['rad_ltp_gt_220_hf_trade', 'rad_ltp_bn_470_hf_trade']
            self.exchange_account_map = {'GATEIO': 'rad_ltp_gt_220_hf_trade', 'BINANCE': 'rad_ltp_bn_470_hf_trade'}  # 交易所与账户的配对关系, 只支持单一交易所对单一账号
            # ******************************无需修改******************************
            self.account_exchange_map = {value: key for key, value in self.exchange_account_map.items()}
            self.ac_mgr = AccountManager(list(self.account_exchange_map.keys()))
            self.algo_od_mgr = AlgoOrderManager(self.strategy_name)    # 初始化algo_order_mgr
            self.kline_df_update_period = 24  # hours, k线更新周期以及时间周期
            self.kline_df_update_timespan = 5 * 60  # scd, 300秒刷新一次k线
            self.spread_df_update_period = 12  # hours, spread更新周期以及时间周期
            self.spread_df_update_timespan = 60  # scd, 60秒更新一次统计值就可以了
            # ******************************无需修改******************************
            self.pair_info = init_pair_info(self)
            self.kline_need_percent = 0.5
            self.spread_need_percent = 0.5
            self.funding_time_dict = {}
            # 定义一个字典，用于将inst列的字符串值转换为新值
            self.inst_dict = {'SPOT': 'InstType_SPOT', 'SWAP': 'InstType_USDT_SWAP'}
            # load k线
            try:
                # 需要做转换 instType
                kline_df, kline_df_all = init_kline_df(self)
                kline_df_all_load = load_kline_dbp_by_update_period_hours(f'../data_to_csv/kline', self.kline_df_update_period)
                kline_df_all_load['ts'] = kline_df_all_load['barTime']
                kline_df_all_load['instType'] = kline_df_all_load['instType'].replace(self.inst_dict)
                kline_df_all_load = kline_df_all_load[kline_df_all_load['exchId'].isin([exchange1, exchange2])]
                kline_df_all_load = kline_df_all_load[kline_df_all_load['instType'].isin([inst1, inst2])]
                self.kline_df_all = update_kline_df_redis(kline_df_all, kline_df_all_load.to_dict(), self.kline_df_update_period)
                self.kline_df = update_kline_df_out_redis(self.kline_df_all, self)
            except:
                self.kline_df, self.kline_df_all = init_kline_df(self)
            # load k线
            # try:
            #     self.kline_df_all = pd.read_csv(f"./kline_df_all_{self.strategy_name}.csv", index_col='instrument_key')
            #     self.kline_df_all['ts'] = pd.to_datetime(self.kline_df_all['ts'])
            #     self.kline_df_all = self.kline_df_all[self.kline_df_all['ts'] > now_time - timedelta(hours=self.kline_df_update_period)]
            #     self.kline_df = update_kline_df_(self, self.kline_df_all)
            # except:
            #     self.kline_df, self.kline_df_all = init_kline_df(self)
            # self.kline_df, kline_df_all = update_kline_df(self, now_time, self.kline_df_update_period)
            self.logger.save_info('log_info', 'kline_df finished')
            self.last_update_kline_df_time = now_time
            # self.kline_df_all.to_csv(f"./kline_df_all_{self.strategy_name}.csv", index=True)
            # load spread
            # load spread
            # self.spread_df = self.dolphinobj.load_spread(self.pair_instrument_key_list, now_time - timedelta(hours=self.spread_df_update_period), now_time)
            try:
                spread_df = init_spread_df(self)
                spread_df_load = load_kline_dbp_by_update_period_hours(f'../data_to_csv/dbp', self.spread_df_update_period)
                spread_df_load = spread_df_load[spread_df_load['topic'].apply(lambda x: x.split('|')[0].split('.')[0]) == exchange1]
                spread_df_load = spread_df_load[spread_df_load['topic'].apply(lambda x: x.split('|')[1].split('.')[0]) == exchange2]
                spread_df_load = spread_df_load[spread_df_load['topic'].apply(lambda x: x.split('|')[0].split('.')[1]) == inst1]
                spread_df_load = spread_df_load[spread_df_load['topic'].apply(lambda x: x.split('|')[1].split('.')[1]) == inst2]
                # 讲A-B/A变为B-A/A
                spread_df_load[['sba', 'sbb', 'sab', 'saa', 'sbat', 'sbbt', 'sabt', 'saat']] = -spread_df_load[['sba', 'sbb', 'sab', 'saa', 'sbat', 'sbbt', 'sabt', 'saat']]
                self.spread_df = update_spread_df(spread_df, spread_df_load.to_dict(), self.spread_df_update_period)
                # self.spread_df = pd.read_csv(f"./spread_df_{self.strategy_name}.csv", index_col='pair_instrument_key')
                # self.spread_df['generateTs'] = pd.to_datetime(self.spread_df['generateTs'])
            except:
                self.spread_df = init_spread_df(self)
            # try:
            #     self.spread_df = pd.read_csv(f"./spread_df_{self.strategy_name}.csv", index_col='pair_instrument_key')
            #     self.spread_df['generateTs'] = pd.to_datetime(self.spread_df['generateTs'])
            # except:
            #     self.spread_df = init_spread_df(self)
            # self.spread_df = init_spread_df(self)
            self.logger.save_info('log_info', 'spread_df finished')
            # 为了将(A-B)/A转为(B-A)/A 目前读取已经管理好的数据, 不再需要*-1
            # self.spread_df[['spreadBidAsk', 'spreadBidBid', 'spreadAskBid', 'spreadAskAsk',
            #                'spreadBidAskTema', 'spreadBidBidTema', 'spreadAskBidTema', 'spreadAskAskTema']] \
            #     = self.spread_df[['spreadBidAsk', 'spreadBidBid', 'spreadAskBid', 'spreadAskAsk',
            #                'spreadBidAskTema', 'spreadBidBidTema', 'spreadAskBidTema', 'spreadAskAskTema']] * -1
            temp_time = datetime.utcnow()
            # self.spread_df.to_csv(f"./spread_df_{self.strategy_name}.csv", index=True)
            print(f'spread_df to_csv cost: {(datetime.utcnow()-temp_time).total_seconds()} scds')
            # 将信息填入pair_info
            self.pair_info = update_pair_info_by_kline_df(self.pair_info, self.kline_df)
            self.pair_info = update_pair_info_by_spread_df(self.pair_info, self.spread_df, quantile_up=self.quantile_up, quantile_dn=self.quantile_dn)
            self.pair_info = update_pair_info_amount(self.pair_info, self.kline_df, self.max_amount, self.target_amount)
            if self.continue_flag:  # 如果选择继续则会同步
                try:
                    load_pair_info(self, self.reset_volume_flag)
                except:
                    pass
            # 查询数据库并更新funding_interval
            interval_df = get_bn_gt_funding_interval()
            active_df = interval_df.reindex(self.pair_info['active_instrument_key'])
            passive_df = interval_df.reindex(self.pair_info['passive_instrument_key'])
            self.pair_info['active_funding_interval'] = active_df['funding_rate_interval'].values
            self.pair_info['passive_funding_interval'] = passive_df['funding_rate_interval'].values
            self.pair_info = reset_passive_price(self.pair_info)
            temp_time = datetime.utcnow()
            self.pair_info.to_csv(f"./pair_info/{self.strategy_name}.csv", index=True)
            print(f'pair_info to_csv cost: {(datetime.utcnow()-temp_time).total_seconds()} scds')
            # 播报策略启动通知
            self.larking.post_lark_pure(f'【{self.strategy_name}】 => start strategy')
            # 修改初始化完成标记
            self.init_finished = True
            self.logger.save_info('log_info', 'init finished')
        except:
            self.error_flag = True
            report_error_flag(self.larking, self.logger, self.strategy_name)

    def on_dbp_data(self, channel, msg, event_time):
        # self.logger.save_info('log_info', f'on_dbp_data')
        try:
            # 更新价差到temp_dbp_data_list和last_spread
            if msg['topic'] in self.pair_instrument_key_list:
                # 转换负号, 如果按照(B-A)/A则不再需要
                msg['sba'] = msg['sba'] * -1
                msg['sbb'] = msg['sbb'] * -1
                msg['sab'] = msg['sab'] * -1
                msg['saa'] = msg['saa'] * -1
                msg['sbat'] = msg['sbat'] * -1
                msg['sbbt'] = msg['sbbt'] * -1
                msg['sabt'] = msg['sabt'] * -1
                msg['saat'] = msg['saat'] * -1
                active_instrument_key = msg['topic'].split('|')[0]
                passive_instrument_key = msg['topic'].split('|')[1]
                # print(active_instrument_key)
                # print(passive_instrument_key)
                if active_instrument_key in self.funding_time_dict:
                    msg['aft'] = self.funding_time_dict[active_instrument_key]
                if passive_instrument_key in self.funding_time_dict:
                    msg['pft'] = self.funding_time_dict[passive_instrument_key]
                # print(msg)
                self.temp_dbp_data_list.append(msg)
                self.last_spread[msg['topic']] = msg
        except:
            self.error_flag = True
            report_error_flag(self.larking, self.logger, self.strategy_name)

    def on_aec(self, channel, msg, event_time):
        try:
            self.logger.save_info('log_info', f'on_aec')
            if msg['clientOrderId'] not in self.algo_od_mgr.strategy_order_id:
                return
            self.logger.save_info('log_info', msg)
            algo_order = self.algo_od_mgr.update_order_on_aec(msg)
            self.algo_od_mgr.save_algo_order(self, algo_order)
            self.pair_info.loc[algo_order.pairInstrumentKey, 'status'] = algo_order.orderStatus
        except:
            self.error_flag = True
            report_error_flag(self.larking, self.logger, self.strategy_name)

    def on_db_data(self, channel, msg, event_time):
        try:
            if msg['instType'] == 'SWAP':
                msg['instType'] = 'InstType_USDT_SWAP'
            # print(msg)
            self.temp_db_data_list.append(msg)
        except:
            self.error_flag = True
            report_error_flag(self.larking, self.logger, self.strategy_name)

    def on_utrade(self, channel, msg, event_time):
        try:
            self.logger.save_info('log_info', f'on_utrade')
            # 根据utrade回报更新algo_order和pair_info
            if msg['clientOrderId'] not in self.algo_od_mgr.strategy_order_id:
                return
            self.logger.save_info('log_info', msg)
            if 'errMsg' in msg and (msg['errMsg'] == 'can not find algoOrder!' or msg['errMsg'] == 'utrade already has same clientOrderId algoOrder!'):
                # 如果Utrade无此订单, 则只更新algo_order状态, 不更新pair_info, 因为里面的信息都是错的
                algo_order = self.algo_od_mgr.update_not_find_order_on_utrade(msg)
                self.algo_od_mgr.save_algo_order(self, algo_order)
                return
            else:
                algo_order = self.algo_od_mgr.update_order_on_utrade(msg)
                self.algo_od_mgr.save_algo_order(self, algo_order)
            if algo_order is None:
                return
            # 更新pair_info
            if self.pair_info.loc[algo_order.pairInstrumentKey, 'status'] == CommandType.CommandType_ERROR:
                cmd_type = CommandType.CommandType_ERROR
            else:
                cmd_type = [algo_order.orderStatus, CommandType.CommandType_READY][algo_order.orderStatus in [CommandType.CommandType_CANCELED, CommandType.CommandType_FINISHED]]
            self.pair_info.loc[algo_order.pairInstrumentKey, ['status',
                                                              'pairTotalVolume',
                                                              'pairActiveTotalPrice',
                                                              'pairPassiveTotalPrice',
                                                              'ttFloatPNL',
                                                              'ttTotalPNL',
                                                              'mtFloatPNL',
                                                              'mtTotalPNL']] = \
                [cmd_type,
                 algo_order.pairTotalVolume,
                 algo_order.pairActiveTotalPrice,
                 algo_order.pairPassiveTotalPrice,
                 msg['jsonBody']['TakerTakerPosition']['pnl'],
                 msg['jsonBody']['TakerTakerPosition']['totalPnl'],
                 msg['jsonBody']['MakerTakerPosition']['pnl'],
                 msg['jsonBody']['MakerTakerPosition']['totalPnl'],
                 ]
            # 删除完结algo_order
            if algo_order.orderStatus in [CommandType.CommandType_CANCELED, CommandType.CommandType_FINISHED, CommandType.CommandType_ERROR]:
                self.algo_od_mgr.delete_order_by_order(algo_order)
                self.pair_info.loc[algo_order.pairInstrumentKey, 'strategy_order_id'] = ''
                if self.pair_info.loc[algo_order.pairInstrumentKey, 'auto_flag'] == False:
                    # 如果是手动订单走入终结态, 需要恢复为自动模式, 不然可能进行重复报单
                    self.pair_info.loc[algo_order.pairInstrumentKey, 'auto_flag'] = True
                    self.pair_info.loc[algo_order.pairInstrumentKey, 'profitSwitch'] = True
                # 如果某一边仓位平完需要将真实持仓量设置为0
                if abs(self.pair_info.loc[algo_order.pairInstrumentKey, 'pairTotalVolume']) <= 0.00000001:
                    self.pair_info.loc[algo_order.pairInstrumentKey, 'activeRealPosition'] = 0
                    self.pair_info.loc[algo_order.pairInstrumentKey, 'passiveRealPosition'] = 0
            # 播报Error
            if algo_order.orderStatus in [CommandType.CommandType_ERROR]:
                # 这时候需要报警进行人工处理(在信息表上做标记), 处理好后才可以继续报单, 人工执为False时这个对子才会继续交易
                self.pair_info.loc[algo_order.pairInstrumentKey]['error_flag'] = True
                self.pair_info.loc[algo_order.pairInstrumentKey]['error_json'] = msg['jsonBody']
                # report error order
                report_error_algo_order(algo_order, msg, self.strategy_name, self.larking, self.logger)
            # 存储pair_info
            self.pair_info.to_csv(f"./pair_info/{self.strategy_name}.csv", index=True)
        except:
            self.error_flag = True
            report_error_flag(self.larking, self.logger, self.strategy_name)

    def on_position(self, position):
        try:
            print(position)
            # self.logger.save_info('log_info', f'on_position')
            self.ac_mgr.update_account_manager_on_position(position)
            liquid_check(self.pair_info, position, self.instTypeMap, self.exchTypeMap)
            self.pair_info = update_pair_info_on_position(self.pair_info, position, self.instTypeMap, self.exchTypeMap)
        except:
            self.error_flag = True
            report_error_flag(self.larking, self.logger, self.strategy_name)

    def on_balance(self, balance):
        try:
            print(balance)
            # self.logger.save_info('log_info', f'on_balance')
            self.ac_mgr.update_account_manager_on_balance(balance)
        except:
            self.error_flag = True
            report_error_flag(self.larking, self.logger, self.strategy_name)

    def on_ordertrade(self, ordertrade):
        return

    def on_timer(self):
        self.logger.save_info('log_info', f'on_timer')
        # # 不进行报单
        # return
        # 策略核心逻辑

        if self.error_flag:
            self.stop_switch = True
        if not self.init_finished:
            return
        try:
            now_time = datetime.utcnow()
            # **********************停止与异常处理**********************
            read_stop_status(self)
            # **********************stop应该进行撤单**********************
            if self.stop_switch:
                for strategy_order_id, algo_order in self.algo_od_mgr.strategy_order_id.items():
                    if algo_order.orderStatus in [CommandType.CommandType_TRADING, CommandType.CommandType_MODIFIED, CommandType.CommandType_QUERIED, CommandType.CommandType_UPDATE]:
                        print(f"cancel_algo_order: {(now_time - self.pair_info.loc[algo_order.pairInstrumentKey, 'satisfy_time']).total_seconds()}")
                        cancel_algo_order(self.aec, self.aec_pb_channel, self.strategy_name, self.aec_name, self.algo_od_mgr, algo_order)
                        self.algo_od_mgr.save_algo_order(self, algo_order)
                        self.pair_info.loc[algo_order.pairInstrumentKey, 'status'] = CommandType.CommandType_CANCEL
                        report_algo_order('cancel_algo_order4stop', algo_order, self.strategy_name, self.larking, self.logger)
            # **********************关闭进程**********************
            if not self.run_switch:
                time.sleep(1)
                print(f'kill platform:run_switch=={self.run_switch}')
                msg = f'【{self.strategy_name}】 => kill strategy'
                self.larking.post_lark_pure(msg)
                self.logger.save_info('log_info', msg)
                time.sleep(1)
                self.pair_info.to_csv(f"./pair_info/{self.strategy_name}.csv", index=True)
                self.pair_info.to_csv(f"./pair_info/{self.strategy_name}_backup.csv", index=True)
                # self.kline_df_all.to_csv(f"./kline_df_all_{self.strategy_name}.csv", index=True)
                # self.spread_df.index.name = 'pair_instrument_key'
                # self.spread_df.to_csv(f"./spread_df_{self.strategy_name}.csv", index=True)
                time.sleep(2)
                os.kill(os.getpid(), signal.SIGKILL)
            print(f'on_timer-0: {(datetime.utcnow() - now_time).total_seconds() * 1000}')

            # **********************Kline数据更新**********************
            if len(self.temp_db_data_list) > 0:
                self.kline_df_all = update_kline_df_redis(self.kline_df_all, self.temp_db_data_list, self.kline_df_update_period)
                self.temp_db_data_list = []
            if (now_time - self.last_update_kline_df_time).total_seconds() > self.kline_df_update_timespan:
                try:
                    # 这里更新统计值
                    self.kline_df = update_kline_df_out_redis(self.kline_df_all, self)
                    # self.kline_df, kline_df_all = update_kline_df(self, now_time, self.kline_df_update_period)  # 更新kline_df
                    self.pair_info = update_pair_info_by_kline_df(self.pair_info, self.kline_df)  # 更新pair_info
                    self.pair_info = update_pair_info_amount(self.pair_info, self.kline_df, self.max_amount, self.target_amount)
                    self.last_update_kline_df_time = now_time
                    print(f'last_update_kline_df_time={self.last_update_kline_df_time}')
                except Exception as e:
                    self.error_flag = True
                    print(f'Kline update error: {e}')
                    report_kline_error(self.strategy_name, self.larking, self.logger)
            print(f'on_timer-1: {(datetime.utcnow() - now_time).total_seconds() * 1000}')
            # **********************Spread数据更新**********************
            if (now_time - self.last_update_spread_df_time).total_seconds() > self.spread_df_update_timespan:
                if len(self.temp_dbp_data_list) > 0:
                    print(f'start len of spread_df: {len(self.spread_df.index)}')
                    self.spread_df = update_spread_df(self.spread_df, self.temp_dbp_data_list, self.spread_df_update_period)
                    print(f'end len of spread_df: {len(self.spread_df.index)}')
                    self.pair_info = update_pair_info_by_spread_df(self.pair_info, self.spread_df, quantile_up=self.quantile_up, quantile_dn=self.quantile_dn)
                    # 更新收取时间
                    temp_funding_time_dict = get_gateio_funding_time()
                    # print('funding_time:')
                    # print(temp_funding_time_dict)
                    if len(temp_funding_time_dict) > 0:
                        # print('funding_time update')
                        self.funding_time_dict = temp_funding_time_dict
                    else:
                        print('len of temp_funding_time_dict==0')
                    # 查询数据库并更新funding_interval
                    interval_df = get_bn_gt_funding_interval()
                    active_df = interval_df.reindex(self.pair_info['active_instrument_key'])
                    passive_df = interval_df.reindex(self.pair_info['passive_instrument_key'])
                    self.pair_info['active_funding_interval'] = active_df['funding_rate_interval'].values
                    self.pair_info['passive_funding_interval'] = passive_df['funding_rate_interval'].values
                    self.temp_dbp_data_list = []
                    self.last_update_spread_df_time = now_time
                    self.start_algo_order = True
            print(f'on_timer-2: {(datetime.utcnow() - now_time).total_seconds() * 1000}')
            if len(self.last_spread) > 0:
                last_spread_df = create_last_spread_df(self.last_spread)
                self.pair_info = update_pair_info_by_last_spread_df(self.pair_info, last_spread_df)
            # **********************滑点数据更新**********************
            # 未来加入真实滑点并不断进行同步
                self.pair_info['activeMakerSlippage'] = 0.0
                self.pair_info['activeTakerSlippage'] = self.slippage_pct_minmove * self.pair_info['active_minmove'] / self.pair_info['activePriceTema'] + self.basic_slippage
                self.pair_info['passiveMakerSlippage'] = 0.0
                self.pair_info['passiveTakerSlippage'] = self.slippage_pct_minmove * self.pair_info['passive_minmove'] / self.pair_info['passivePriceTema'] + self.basic_slippage

                # self.pair_info.loc['GATEIO.InstType_USDT_SWAP.FRONT-USDT|BINANCE.InstType_USDT_SWAP.FRONT-USDT', 'passiveTakerSlippage'] = 0.002  # 调整滑点适应市场
            print(f'on_timer-3: {(datetime.utcnow() - now_time).total_seconds() * 1000}')
            # 策略逻辑
            if not self.start_algo_order:
                return
            # **********************计算funding期望盈亏**********************
            # funding周期相同才能开仓, 否则只平不开
            self.pair_info['funding_time_qualified'] = abs(self.pair_info['activeFundingRateTime'] - self.pair_info['passiveFundingRateTime']) < 60*1000
            # 距离收funding还有几个小时
            self.pair_info['funding_time_left'] = (self.pair_info[['activeFundingRateTime', 'passiveFundingRateTime']].min(axis=1) - datetime.timestamp(now_time)*1000000) / (1000000 * 60 * 60)
            # 正的代表funding盈利, 负的代表funding亏损
            # self.pair_info['open_long_funding_profit'] = self.pair_info['activeFundingRate'] - self.pair_info['passiveFundingRate']
            # self.pair_info['open_short_funding_profit'] = self.pair_info['passiveFundingRate'] - self.pair_info['activeFundingRate']
            # 通过收取时间间隔调整funding预期收益, 另外有限的funding损失才适合开仓
            self.pair_info['open_long_funding_profit'] = self.pair_info['activeFundingRate'] / self.pair_info['active_funding_interval'] * 480 - self.pair_info['passiveFundingRate'] / self.pair_info['passive_funding_interval'] * 480
            self.pair_info['open_short_funding_profit'] = self.pair_info['passiveFundingRate'] / self.pair_info['passive_funding_interval'] * 480 - self.pair_info['activeFundingRate'] / self.pair_info['active_funding_interval'] * 480
            # funding赚钱不计入期望收益, 亏钱期望亏1期
            self.pair_info['open_long_funding_profit'] = np.min([self.pair_info['open_long_funding_profit'].values, 0 * self.pair_info['open_long_funding_profit'].values], axis=0)
            self.pair_info['open_short_funding_profit'] = np.min([self.pair_info['open_short_funding_profit'].values, 0 * self.pair_info['open_short_funding_profit'].values], axis=0)
            # 开仓时候考虑的funding(平仓不变)
            # funding比较大的时候风险大, 这时候如果funding结算期久越要考虑风险
            largeFundingIndex = (abs(self.pair_info['activeFundingRate']) > 0.0015) | (abs(self.pair_info['passiveFundingRate']) > 0.0015)
            Index0to1Hour = (self.pair_info['funding_time_left'] < 1) & (self.pair_info['funding_time_left'] > 0) & largeFundingIndex
            Index1to2Hour = (self.pair_info['funding_time_left'] >= 1) & (self.pair_info['funding_time_left'] < 2) & largeFundingIndex
            Index2toAHour = (self.pair_info['funding_time_left'] > 2) & largeFundingIndex
            self.pair_info['open_long_funding_profit_adj'] = self.pair_info['open_long_funding_profit']
            self.pair_info['open_short_funding_profit_adj'] = self.pair_info['open_short_funding_profit']
            # funding绝对值
            self.pair_info['max_abs_funding_rate'] = np.abs(self.pair_info[['activeFundingRate', 'passiveFundingRate']]).max(axis=1)
            # 修正
            self.pair_info.loc[Index0to1Hour, 'open_long_funding_profit_adj'] = 0.2 * -self.pair_info.loc[Index0to1Hour, 'funding_time_left'] / 1 * self.pair_info.loc[Index0to1Hour, 'max_abs_funding_rate']
            self.pair_info.loc[Index0to1Hour, 'open_short_funding_profit_adj'] = 0.2 * -self.pair_info.loc[Index0to1Hour, 'funding_time_left'] / 1 * self.pair_info.loc[Index0to1Hour, 'max_abs_funding_rate']
            self.pair_info.loc[Index1to2Hour, 'open_long_funding_profit_adj'] = 0.2 * -self.pair_info.loc[Index1to2Hour, 'max_abs_funding_rate']
            self.pair_info.loc[Index1to2Hour, 'open_short_funding_profit_adj'] = 0.2 * -self.pair_info.loc[Index1to2Hour, 'max_abs_funding_rate']
            self.pair_info.loc[Index2toAHour, 'open_long_funding_profit_adj'] = 0.3 * -self.pair_info.loc[Index2toAHour, 'max_abs_funding_rate']
            self.pair_info.loc[Index2toAHour, 'open_short_funding_profit_adj'] = 0.3 * -self.pair_info.loc[Index2toAHour, 'max_abs_funding_rate']
            self.pair_info['open_long_funding_profit_adj'] = self.pair_info[['open_long_funding_profit_adj', 'open_long_funding_profit']].min(axis=1)
            self.pair_info['open_short_funding_profit_adj'] = self.pair_info[['open_short_funding_profit_adj', 'open_short_funding_profit']].min(axis=1)
            # **********************根据分位数计算期望锁定的价差**********************
            # 下面为按照分位数期望锁定的价差, 主要用于判断在适当的分为数下, spread存在波动
            self.pair_info['mt_except_open_long_spread_q_org'] = self.pair_info['spreadAskAskDQ'] * self.spread_adj_pct \
                                     + self.activeMakerFeeRate \
                                     + self.passiveTakerFeeRate \
                                     + self.pair_info['activeMakerSlippage'] \
                                     + self.pair_info['passiveTakerSlippage']
                                     # + 2 * self.pair_info['open_long_funding_profit']
            self.pair_info['mt_except_open_short_spread_q_org'] = self.pair_info['spreadBidBidUQ'] * self.spread_adj_pct \
                                     - self.activeMakerFeeRate \
                                     - self.passiveTakerFeeRate \
                                     - self.pair_info['activeMakerSlippage'] \
                                     - self.pair_info['passiveTakerSlippage'] \
                                     # - 2 * self.pair_info['open_short_funding_profit
            self.pair_info['mt_except_open_long_spread_q_open'] = self.pair_info['spreadAskAskDQ'] * self.spread_adj_pct \
                                     + self.activeMakerFeeRate \
                                     + self.passiveTakerFeeRate \
                                     + self.pair_info['activeMakerSlippage'] \
                                     + self.pair_info['passiveTakerSlippage'] \
                                     + 2 * self.pair_info['open_long_funding_profit']
            self.pair_info['mt_except_open_short_spread_q_open'] = self.pair_info['spreadBidBidUQ'] * self.spread_adj_pct \
                                     - self.activeMakerFeeRate \
                                     - self.passiveTakerFeeRate \
                                     - self.pair_info['activeMakerSlippage'] \
                                     - self.pair_info['passiveTakerSlippage'] \
                                     - 2 * self.pair_info['open_short_funding_profit']
            # 下面的是平仓使用的
            self.pair_info['mt_except_open_long_spread_q'] = self.pair_info['spreadAskAskDQ'] * self.spread_adj_pct \
                                     + self.activeMakerFeeRate \
                                     + self.passiveTakerFeeRate \
                                     + self.pair_info['activeMakerSlippage'] \
                                     + self.pair_info['passiveTakerSlippage'] \
                                     + 0.5*self.pair_info['open_long_funding_profit']
            self.pair_info['mt_except_open_short_spread_q'] = self.pair_info['spreadBidBidUQ'] * self.spread_adj_pct \
                                     - self.activeMakerFeeRate \
                                     - self.passiveTakerFeeRate \
                                     - self.pair_info['activeMakerSlippage'] \
                                     - self.pair_info['passiveTakerSlippage'] \
                                     - 0.5*self.pair_info['open_short_funding_profit']
            # spread_span代表对子多开空开分位数的差值,越大表示在分位数多开空开的利润越大
            self.pair_info['spread_span'] = self.pair_info['spreadBidBidUQ'] - self.pair_info['spreadAskAskDQ']  # 这里需要考虑成扣掉滑点手续费后计算的波动
            # **********************根据当前价差计算现在可以锁定的价差,如果希望捕捉瞬间机会就用现值,一般而言应该用价差的短期ema**********************
            # 下面为按照当前价差均值期望锁定的价差, 用于计算当前是否适合开仓
            self.pair_info['mt_except_open_long_spread_n_org'] = self.pair_info['spreadAskAskTema'] \
                                     + self.activeMakerFeeRate \
                                     + self.passiveTakerFeeRate \
                                     + self.pair_info['activeMakerSlippage'] \
                                     + self.pair_info['passiveTakerSlippage'] \
                                     # + 2*self.pair_info['open_long_funding_profit']
            # pair_info['spreadAskAskTema']
            self.pair_info['mt_except_open_short_spread_n_org'] = self.pair_info['spreadBidBidTema'] \
                                     - self.activeMakerFeeRate \
                                     - self.passiveTakerFeeRate \
                                     - self.pair_info['activeMakerSlippage'] \
                                     - self.pair_info['passiveTakerSlippage'] \
                                     # - 2*self.pair_info['open_short_funding_profit']
            self.pair_info['mt_except_open_long_spread_n_open'] = self.pair_info['spreadAskAskTema'] \
                                     + self.activeMakerFeeRate \
                                     + self.passiveTakerFeeRate \
                                     + self.pair_info['activeMakerSlippage'] \
                                     + self.pair_info['passiveTakerSlippage'] \
                                     + 2*self.pair_info['open_long_funding_profit']
            # pair_info['spreadAskAskTema']
            self.pair_info['mt_except_open_short_spread_n_open'] = self.pair_info['spreadBidBidTema'] \
                                     - self.activeMakerFeeRate \
                                     - self.passiveTakerFeeRate \
                                     - self.pair_info['activeMakerSlippage'] \
                                     - self.pair_info['passiveTakerSlippage'] \
                                     - 2*self.pair_info['open_short_funding_profit']
            self.pair_info['mt_except_open_long_spread_n'] = self.pair_info['spreadAskAskTema'] \
                                     + self.activeMakerFeeRate \
                                     + self.passiveTakerFeeRate \
                                     + self.pair_info['activeMakerSlippage'] \
                                     + self.pair_info['passiveTakerSlippage'] \
                                     + 0.5*self.pair_info['open_long_funding_profit']
            # pair_info['spreadAskAskTema']
            self.pair_info['mt_except_open_short_spread_n'] = self.pair_info['spreadBidBidTema'] \
                                     - self.activeMakerFeeRate \
                                     - self.passiveTakerFeeRate \
                                     - self.pair_info['activeMakerSlippage'] \
                                     - self.pair_info['passiveTakerSlippage'] \
                                     - 0.5*self.pair_info['open_short_funding_profit']

            # pair_info['spreadBidBidTema']
            # **********************按照期望平仓计算的开仓锁定价差**********************
            # 主动腿空被动腿多, 越负的时候越做, funding赚钱可以少负一点
            self.pair_info['mt_except_open_long_spread'] = self.pair_info['mt_except_open_short_spread_q_org'] + 2*self.pair_info['open_long_funding_profit_adj'] - self.openProfitPct
            # 主动腿多被动腿空, 越正的时候越做, funding赚钱可以少正一点
            self.pair_info['mt_except_open_short_spread'] = self.pair_info['mt_except_open_long_spread_q_org'] - 2*self.pair_info['open_short_funding_profit_adj'] + self.openProfitPct
            # 在分位数和最少所定价中取最大最小值
            self.pair_info['mt_except_open_long_spread'] = self.pair_info[['mt_except_open_long_spread_q_open', 'mt_except_open_long_spread']].min(axis=1)
            self.pair_info['mt_except_open_short_spread'] = self.pair_info[['mt_except_open_short_spread_q_open', 'mt_except_open_short_spread']].max(axis=1)
            # 按照min_spread_target调整, 开仓参数
            self.pair_info['mt_except_open_long_spread'] = self.pair_info['mt_except_open_long_spread'].apply(lambda x: min(x, -(self.min_spread_target + 0.00005)))
            self.pair_info['mt_except_open_short_spread'] = self.pair_info['mt_except_open_short_spread'].apply(lambda x: max(x, (self.min_spread_target + 0.00005)))
            # **********************按照mt的期望价差计算tt期望价差**********************
            # 主动腿空被动腿多, 越负的时候做多, funding赚钱可以少负一点, 这里需要演绎一下, 现在的逻辑不一定对
            self.pair_info['tt_except_open_long_spread'] = self.pair_info['mt_except_open_long_spread'] - self.tt_add_percent
            self.pair_info['tt_except_open_short_spread'] = self.pair_info['mt_except_open_short_spread'] + self.tt_add_percent
            self.pair_info['tt_except_open_long_spread_q'] = self.pair_info['mt_except_open_long_spread_q'] - self.tt_add_percent
            self.pair_info['tt_except_open_short_spread_q'] = self.pair_info['mt_except_open_short_spread_q'] + self.tt_add_percent
            temp_index = self.pair_info['active_calculate_type'] == 0
            self.pair_info.loc[temp_index, 'positionValue'] = self.pair_info.loc[temp_index, 'pairTotalVolume'] * self.pair_info.loc[temp_index, 'active_multiple'] * self.pair_info.loc[temp_index, 'activePriceTema']
            self.pair_info.loc[temp_index, 'activePositionValue'] = self.pair_info.loc[temp_index, 'activeRealPosition'] * self.pair_info.loc[temp_index, 'active_multiple'] * self.pair_info.loc[temp_index, 'activePriceTema']
            temp_index = self.pair_info['active_calculate_type'] == 1
            self.pair_info.loc[temp_index, 'positionValue'] = self.pair_info.loc[temp_index, 'pairTotalVolume'] * self.pair_info.loc[temp_index, 'active_multiple']
            self.pair_info.loc[temp_index, 'activePositionValue'] = self.pair_info.loc[temp_index, 'activeRealPosition'] * self.pair_info.loc[temp_index, 'active_multiple']
            # **********************以下为基于上述计算形成的逻辑判断**********************
            # 判断当前是否具备开仓条件
            self.pair_info['except_open_long_flag'] = self.pair_info['mt_except_open_long_spread_n_org'] < self.pair_info['mt_except_open_long_spread']  # 满足这个条件说明当前能锁定的价差大于开仓目标价差
            self.pair_info['except_open_short_flag'] = self.pair_info['mt_except_open_short_spread_n_org'] > self.pair_info['mt_except_open_short_spread']  # 满足这个条件说明当前能锁定的价差大于开仓目标价差
            self.pair_info['except_open_long_flag'] = self.pair_info['except_open_long_flag'] & (self.pair_info['mt_except_open_long_spread'] < -self.min_spread_target)
            self.pair_info['except_open_short_flag'] = self.pair_info['except_open_short_flag'] & (self.pair_info['mt_except_open_short_spread'] > self.min_spread_target)
            self.pair_info['except_open_long_flag'] = self.pair_info['except_open_long_flag'] & (self.pair_info['open_long_funding_profit'] > -0.0003)
            self.pair_info['except_open_short_flag'] = self.pair_info['except_open_short_flag'] & (self.pair_info['open_short_funding_profit'] > -0.0003)
            # 根据持仓饱和度调节平仓盈利要求
            close_long_index = self.pair_info['pairTotalVolume'] <= -self.pair_info['minVolume']
            close_short_index = self.pair_info['pairTotalVolume'] >= self.pair_info['minVolume']
            # close_profit越大代表按照分位数平仓利润越大,利润越大调节空间越大,利润大更适合平仓
            self.pair_info['close_profit'] = 0
            self.pair_info.loc[close_long_index, 'close_profit'] = self.pair_info.loc[close_long_index, 'mt_except_open_short_spread_n_org'] - (self.pair_info.loc[close_long_index, 'pairPassiveTotalPrice'] / self.pair_info.loc[close_long_index, 'pairActiveTotalPrice'] - 1 + self.pair_info.loc[close_long_index, 'profitPct'])
            self.pair_info.loc[close_short_index, 'close_profit'] = -self.pair_info.loc[close_short_index, 'mt_except_open_long_spread_n_org'] + (self.pair_info.loc[close_short_index, 'pairPassiveTotalPrice'] / self.pair_info.loc[close_short_index, 'pairActiveTotalPrice'] - 1 - self.pair_info.loc[close_short_index, 'profitPct'])
            self.pair_info['close_profit'] = self.pair_info['close_profit'].apply(lambda x: max(x, 0))
            active_close_pnl, active_float_pnl = self.ac_mgr.get_target_account_usdt_swap_pnl(self.activeAccountId)
            passive_close_pnl, passive_float_pnl = self.ac_mgr.get_target_account_usdt_swap_pnl(self.passiveAccountId)
            active_total_pnl = active_close_pnl + active_float_pnl
            passive_total_pnl = passive_close_pnl + passive_float_pnl
            position_value_all = self.pair_info['positionValue'].abs().sum()  # 虚拟持仓市值
            position_value_real_all = self.pair_info['activePositionValue'].abs().sum()  # 物理持仓市值
            position_value_both_max = max(position_value_all, position_value_real_all)
            self.max_close_pnl = max(self.max_close_pnl, active_close_pnl + passive_close_pnl)
            if self.max_close_pnl > 0:
                drawdown = 1 - (active_close_pnl + passive_close_pnl) / self.max_close_pnl
            else:
                drawdown = 0
                return  # 这里需要恢复!!!!!

            adj_pct = 0
            self.min_profit_target = self.min_profit_target_org
            self.min_spread_span = self.min_spread_span_org
            self.openProfitPct = self.openProfitPct_org
            # self.max_position_value = 150000
            # self.just_close_flag = False
            # 当持仓市值大于最大持仓市值或者主动腿被动腿有一边杠杆大于配置水平时停止开仓
            if position_value_all - self.max_position_value > 0 or (position_value_both_max / active_total_pnl > self.leverage) or (position_value_both_max / passive_total_pnl > self.leverage):
                self.just_close_flag = True
                self.logger.save_info('log_info', f'just_close_flag=True position_value_all={position_value_all}  position_value_both_max={position_value_both_max}  active_total_pnl={active_total_pnl}  passive_total_pnl={passive_total_pnl}')
            else:
                self.just_close_flag = False
            if (position_value_both_max / active_total_pnl > 0.95 * self.leverage) or (position_value_both_max / passive_total_pnl > 0.95 * self.leverage):
                adj_pct = 0.2
                self.min_profit_target = 2 * self.min_profit_target_org
                self.min_spread_span = 2 * self.min_spread_span_org
                self.openProfitPct = 2 * self.openProfitPct_org
            elif (position_value_both_max / active_total_pnl > 0.9 * self.leverage) or (position_value_both_max / passive_total_pnl > 0.9 * self.leverage):
                adj_pct = 0.1
                self.min_profit_target = 1.5 * self.min_profit_target_org
                self.min_spread_span = 1.5 * self.min_spread_span_org
                self.openProfitPct = 1.5 * self.openProfitPct_org

            self.logger.save_info('log_info', f'just_close_flag={self.just_close_flag}  adj_pct={adj_pct}  min_profit_target={self.min_profit_target}  min_spread_span={self.min_spread_span}  openProfitPct={self.openProfitPct}  active_value/pnl: {position_value_both_max / (self.leverage * active_total_pnl)}  passive_value/pnl: {position_value_both_max / (self.leverage * passive_total_pnl)}')
            self.pair_info['adj_profit'] = self.pair_info['close_profit'] * adj_pct
            self.pair_info['adj_profit'] = self.pair_info[['adj_profit', 'profitPct']].min(axis=1)
            self.pair_info['adj_profit'] = self.pair_info['adj_profit'].apply(lambda x: max(x, 0))
            # open_long代表做多价差,之前锁定在低价差,主动腿持仓方向<0,越大越应该close_long
            self.pair_info['except_close_long_flag'] = (self.pair_info['mt_except_open_short_spread_n_org'] > self.pair_info['mt_except_open_short_spread_q'] - self.pair_info['adj_profit']) & (self.pair_info['pairTotalVolume'] <= -self.pair_info['minVolume'])  # 满足这个条件说明当前能锁定的价差大于开仓目标价差
            # open_short代表做空价差,之前锁定在高价差,主动腿持仓方向>0,越小越应该close_short
            self.pair_info['except_close_short_flag'] = (self.pair_info['mt_except_open_long_spread_n_org'] < self.pair_info['mt_except_open_long_spread_q'] + self.pair_info['adj_profit']) & (self.pair_info['pairTotalVolume'] >= self.pair_info['minVolume'])  # 满足这个条件说明当前能锁定的价差大于开仓目标价差
            # 应该结合仓位和profit再进行判断,如果不满足盈利条件则flag为False
            temp_index = (self.pair_info['except_close_long_flag']) & (self.pair_info['profitSwitch']) & (self.pair_info['mt_except_open_short_spread_n_org'] < self.pair_info['pairPassiveTotalPrice'] / self.pair_info['pairActiveTotalPrice'] - 1 + self.pair_info['profitPct'])
            self.pair_info.loc[temp_index, 'except_close_long_flag'] = False
            temp_index = (self.pair_info['except_close_short_flag']) & (self.pair_info['profitSwitch']) & (self.pair_info['mt_except_open_long_spread_n_org'] > self.pair_info['pairPassiveTotalPrice'] / self.pair_info['pairActiveTotalPrice'] - 1 - self.pair_info['profitPct'])
            self.pair_info.loc[temp_index, 'except_close_short_flag'] = False

            self.pair_info['except_long_profit'] = self.pair_info['mt_except_open_short_spread_q_org'] - self.pair_info['mt_except_open_long_spread_n_org'] + 2*self.pair_info['open_long_funding_profit_adj']
            self.pair_info['except_short_profit'] = self.pair_info['mt_except_open_short_spread_n_org'] + 2*self.pair_info['open_short_funding_profit_adj'] - self.pair_info['mt_except_open_long_spread_q_org']
            self.pair_info['except_profit'] = self.pair_info[['except_long_profit', 'except_short_profit']].max(axis=1)
            self.pair_info['spread_span_flag'] = self.pair_info['spread_span'] > self.min_spread_span
            # 利润调整系数, 流动性越好调整系数约趋近于1, 流动性越差调整系数越趋近于0
            self.pair_info['expectProfitAdj'] = 1
            adj_index_1 = self.pair_info['active_volume'] / self.pair_info['active_depth_volume'] < 1.5
            adj_index_2 = self.pair_info['active_volume'] / self.pair_info['active_depth_volume'] < 1
            adj_index_3 = self.pair_info['active_volume'] / self.pair_info['active_depth_volume'] < 0.75
            adj_index_4 = self.pair_info['active_volume'] / self.pair_info['active_depth_volume'] < 0.5
            self.pair_info.loc[adj_index_1, 'expectProfitAdj'] = 1 / 1.5
            self.pair_info.loc[adj_index_2, 'expectProfitAdj'] = 1 / 2
            self.pair_info.loc[adj_index_3, 'expectProfitAdj'] = 1 / 3
            self.pair_info.loc[adj_index_4, 'expectProfitAdj'] = 1 / 4
            self.pair_info['except_profit_flag'] = self.pair_info['except_profit'] * self.pair_info['expectProfitAdj'] > self.min_profit_target
            self.pair_info['except_amount_flag'] = (self.pair_info['active_amount'] > self.instrument_daily_amount) & (self.pair_info['passive_amount'] > self.instrument_daily_amount)

            self.pair_info = calculate_pair_order_params(self.pair_info, self.open_max_fundingrate)

            print(f'on_timer-4: {(datetime.utcnow() - now_time).total_seconds() * 1000}')
            spread_qualified_index = (now_time.timestamp() * 1000000 - self.pair_info['lastGenerateTS']) < 30 * 1000000
            spread_qualified_index = spread_qualified_index & (self.pair_info['spread_count'] > self.spread_df_update_period * 60 * 60 / 5 * self.spread_need_percent)

            na_position_index = self.pair_info.loc[:, 'activeRealPrice'].isna() | self.pair_info.loc[:, 'passiveRealPrice'].isna()
            exposure_qualified_index = na_position_index | ((self.pair_info.loc[:, 'activeRealPosition'] * self.pair_info.loc[:, 'active_multiple'] + self.pair_info.loc[:, 'passiveRealPosition'] * self.pair_info.loc[:, 'passive_multiple']).abs() / self.pair_info.loc[:, 'active_multiple'] < 4 * self.pair_info.loc[:, 'ttTargetVolume'])

            # 锁定价差过差, 锁定交易对
            # self.pair_info['unqualified_spread_flag'] = \
            #     ((self.pair_info['positionValue'] > self.target_amount * 5) & (self.pair_info['pairPassiveTotalPrice'] / self.pair_info['pairActiveTotalPrice'] - 1 < -0.0003)) | \
            #     ((self.pair_info['positionValue'] < -self.target_amount * 5) & (self.pair_info['pairPassiveTotalPrice'] / self.pair_info['pairActiveTotalPrice'] - 1 > 0.0003))

            # self.pair_info['unqualified_spread_flag'] = \
            #     ((self.pair_info['positionValue'] > self.target_amount * 5) & ((self.pair_info['passiveRealPrice'] / self.pair_info['activeRealPrice'] - 1 < -0.0003) | (self.pair_info['pairPassiveTotalPrice'] / self.pair_info['pairActiveTotalPrice'] - 1 < -0.0003))) | \
            #     ((self.pair_info['positionValue'] < -self.target_amount * 5) & ((self.pair_info['passiveRealPrice'] / self.pair_info['activeRealPrice'] - 1 > 0.0003) | (self.pair_info['pairPassiveTotalPrice'] / self.pair_info['pairActiveTotalPrice'] - 1 > 0.0003)))
            self.pair_info['unqualified_spread_flag'] = \
                ((self.pair_info['positionValue'] > self.target_amount * 5) & (self.pair_info['pairPassiveTotalPrice'] / self.pair_info['pairActiveTotalPrice'] - 1 < -0.0003)) | \
                ((self.pair_info['positionValue'] < -self.target_amount * 5) & (self.pair_info['pairPassiveTotalPrice'] / self.pair_info['pairActiveTotalPrice'] - 1 > 0.0003))

            # 满足开仓条件, 如果接近开满应该考虑开仓条件满足也不报单
            open_satisfy_index = (((self.pair_info['except_open_long_flag'] == True) & (self.pair_info['pairTotalVolume'] > self.pair_info['mtOLEndVolume'] + self.pair_info['mtTargetVolume'])) | ((self.pair_info['except_open_short_flag'] == True) & (self.pair_info['pairTotalVolume'] < self.pair_info['mtOSEndVolume'] - self.pair_info['mtTargetVolume']))) \
                      & (self.pair_info['except_profit_flag'] == True) \
                      & (self.pair_info['except_amount_flag'] == True) \
                      & (self.pair_info['spread_span_flag'] == True) \
                      & (spread_qualified_index == True) \
                      & (self.pair_info['unqualified_spread_flag'] == False) \
                      & (self.pair_info['funding_time_qualified'] == True) \
                      & (self.pair_info['stop_flag'] == False) \
                      & (self.pair_info['close_flag'] == False) \
                      & (exposure_qualified_index == True) \
                      & (self.pair_info.loc[:, 'activeFundingRate'].abs() <= self.open_max_fundingrate) \
                      & (self.pair_info.loc[:, 'passiveFundingRate'].abs() <= self.open_max_fundingrate) \
                      & (self.pair_info['active_kline_count'] > self.kline_df_update_period * 60 * self.kline_need_percent) \
                      & (self.pair_info['active_volume'] / self.pair_info['active_depth_volume'] > 1.5)
            # 满足平仓条件
            close_satisfy_index = (self.pair_info['except_close_long_flag'] | self.pair_info['except_close_short_flag']) \
                                   & (spread_qualified_index == True) \
                                   & (self.pair_info['stop_flag'] == False) \
                                   & (exposure_qualified_index == True)
            # 报单逻辑
            pend_index = (self.pair_info['status'] == CommandType.CommandType_READY) & (open_satisfy_index)
            self.pair_info.loc[open_satisfy_index, 'satisfy_time'] = now_time  # 满足交易条件时间
            pair_info_ready = self.pair_info.loc[pend_index, :]
            pair_info_ready = pair_info_ready.sort_values('except_profit', ascending=False)  # pair_info_ready是适合进行报单的对子信息
            # 手动操作优先
            manual_index = (self.pair_info['status'] == CommandType.CommandType_READY) & (self.pair_info['auto_flag'] == False) & (self.pair_info['stop_flag'] == False)
            pair_info_manual = self.pair_info.loc[manual_index, :]
            pair_info_manual['position_value'] = pair_info_manual['positionValue'].abs()
            pair_info_manual = pair_info_manual.sort_values('position_value', ascending=False)
            self.pair_info.loc[manual_index, 'satisfy_time'] = now_time
            # 计算适合平仓的订单
            close_pend_index = (self.pair_info['status'] == CommandType.CommandType_READY) & close_satisfy_index
            pair_info_close_ready = self.pair_info.loc[close_pend_index, :]
            pair_info_close_ready['position_value'] = pair_info_close_ready['positionValue'].abs()
            pair_info_close_ready = pair_info_close_ready.sort_values('position_value', ascending=False)  # pair_info_ready是适合进行报单的对子信息
            self.pair_info.loc[close_satisfy_index, 'satisfy_time'] = now_time
            # 撤单逻辑, 在交易过程中的订单
            pair_info_trading = self.pair_info[(self.pair_info['status'] != CommandType.CommandType_READY) & (self.pair_info['status'] != CommandType.CommandType_ERROR)]
            # 可以进行撤单操作的订单
            pair_info_trading_1 = self.pair_info[self.pair_info['status'].isin([CommandType.CommandType_TRADING, CommandType.CommandType_MODIFIED, CommandType.CommandType_QUERIED])]
            pair_info_error = self.pair_info[self.pair_info['status'] == CommandType.CommandType_ERROR]
            pair_info_trading_2 = self.pair_info.loc[(close_pend_index == False) & (self.pair_info['status'].isin([CommandType.CommandType_TRADING, CommandType.CommandType_MODIFIED, CommandType.CommandType_QUERIED])), :]
            pair_info_trading_2 = pair_info_trading_2.sort_values('except_profit', ascending=False)
            # **********************播报**********************
            if (now_time - self.last_larking_time).total_seconds() > 60*2.5:
                report_stats(active_total_pnl, passive_total_pnl, drawdown, self.just_close_flag, self.ac_mgr, self.algo_od_mgr, self.pair_info, self.strategy_name, self.stats_larking, self.logger)
                self.last_larking_time = now_time
            if (now_time - self.last_funding_larking_time).total_seconds() > 60*10:
                report_funding_risk(self.strategy_name, self.pair_info, self.stats_larking)
                self.last_funding_larking_time = now_time
            print(f'on_timer-5: {(datetime.utcnow() - now_time).total_seconds() * 1000}')
            # **********************算法单报单逻辑**********************
            # 新增算法单逻辑
            close_count = 0  # 平仓单数量
            for strategy_order_id, algo_order in self.algo_od_mgr.strategy_order_id.items():
                if hasattr(algo_order, 'operate_tag') and algo_order.operate_tag == 'Close':
                    close_count += 1
            if not self.stop_switch:
                if len(pair_info_trading.index) < self.max_algo_orders:
                    if len(pair_info_manual.index) > 0:
                        # 最优先处理手动平仓单
                        new_pair_info = pair_info_manual.iloc[0]
                        algo_order = self.algo_od_mgr.create_algo_pair_order(self, new_pair_info)
                        # 这说明不能接受双taker
                        if algo_order.pairInstrumentKey not in self.algo_od_mgr.instrument_key or len(self.algo_od_mgr.instrument_key[algo_order.pairInstrumentKey]) < self.max_same_instrument_orders:
                            if self.just_close_flag or new_pair_info['funding_time_qualified'] == False or new_pair_info['unqualified_spread_flag'] == True:
                                algo_order.ttOLSwitch = False
                                algo_order.ttOSSwitch = False
                                algo_order.mtOLSwitch = False
                                algo_order.mtOSSwitch = False
                            algo_order.operate_tag = 'Manual'
                            create_algo_order(self.aec, self.aec_pb_channel, self.strategy_name, self.aec_name, self.algo_od_mgr, algo_order)
                            self.algo_od_mgr.save_algo_order(self, algo_order)
                            self.pair_info.loc[algo_order.pairInstrumentKey, 'status'] = algo_order.orderStatus
                            self.pair_info.loc[algo_order.pairInstrumentKey, 'strategy_order_id'] = algo_order.strategyOrderId
                            report_algo_order('create_manual_algo_order', algo_order, self.strategy_name, self.larking, self.logger)
                        else:
                            report_algo_order_count_error(algo_order, self.algo_od_mgr, self.strategy_name, self.larking, self.logger)
                    elif len(pair_info_close_ready.index) > 0 and close_count < self.max_algo_orders * 0.7:
                        # 在做平仓单时没有允许开仓
                        new_pair_info = pair_info_close_ready.iloc[0]
                        algo_order = self.algo_od_mgr.create_algo_pair_order(self, new_pair_info)
                        if algo_order.pairInstrumentKey not in self.algo_od_mgr.instrument_key or len(self.algo_od_mgr.instrument_key[algo_order.pairInstrumentKey]) < self.max_same_instrument_orders:
                            if self.just_close_flag or new_pair_info['funding_time_qualified'] == False or new_pair_info['unqualified_spread_flag'] == True:
                                algo_order.ttOLSwitch = False
                                algo_order.ttOSSwitch = False
                                algo_order.mtOLSwitch = False
                                algo_order.mtOSSwitch = False
                            algo_order.operate_tag = 'Close'
                            create_algo_order(self.aec, self.aec_pb_channel, self.strategy_name, self.aec_name, self.algo_od_mgr, algo_order)
                            self.algo_od_mgr.save_algo_order(self, algo_order)
                            self.pair_info.loc[algo_order.pairInstrumentKey, 'status'] = algo_order.orderStatus
                            self.pair_info.loc[algo_order.pairInstrumentKey, 'strategy_order_id'] = algo_order.strategyOrderId
                            report_algo_order('create_close_algo_order', algo_order, self.strategy_name, self.larking, self.logger)
                        else:
                            report_algo_order_count_error(algo_order, self.algo_od_mgr, self.strategy_name, self.larking, self.logger)
                    else:
                        if len(pair_info_ready.index) > 0 and not self.just_close_flag:
                            new_pair_info = pair_info_ready.iloc[0]
                            algo_order = self.algo_od_mgr.create_algo_pair_order(self, new_pair_info)
                            if algo_order.pairInstrumentKey not in self.algo_od_mgr.instrument_key or len(self.algo_od_mgr.instrument_key[algo_order.pairInstrumentKey]) < self.max_same_instrument_orders:
                                if self.just_close_flag or new_pair_info['funding_time_qualified'] == False or new_pair_info['unqualified_spread_flag'] == True:
                                    algo_order.ttOLSwitch = False
                                    algo_order.ttOSSwitch = False
                                    algo_order.mtOLSwitch = False
                                    algo_order.mtOSSwitch = False
                                algo_order.operate_tag = 'Open'
                                create_algo_order(self.aec, self.aec_pb_channel, self.strategy_name, self.aec_name, self.algo_od_mgr, algo_order)
                                self.algo_od_mgr.save_algo_order(self, algo_order)
                                self.pair_info.loc[algo_order.pairInstrumentKey, 'status'] = algo_order.orderStatus
                                self.pair_info.loc[algo_order.pairInstrumentKey, 'strategy_order_id'] = algo_order.strategyOrderId
                                report_algo_order('create_open_algo_order', algo_order, self.strategy_name, self.larking, self.logger)
                            else:
                                report_algo_order_count_error(algo_order, self.algo_od_mgr, self.strategy_name, self.larking, self.logger)
            # 撤单逻辑, 长期没有交易机会需要进行撤单
            for strategy_order_id, algo_order in self.algo_od_mgr.strategy_order_id.items():
                if algo_order.orderStatus in [CommandType.CommandType_TRADING, CommandType.CommandType_MODIFIED, CommandType.CommandType_QUERIED, CommandType.CommandType_UPDATE]:
                    if self.pair_info.loc[algo_order.pairInstrumentKey, 'auto_flag'] == False:
                        # 如果是手动单, 不进行撤单
                        continue
                    if ((now_time - self.pair_info.loc[algo_order.pairInstrumentKey, 'satisfy_time']).total_seconds() > self.algo_order_cancel_time) or self.stop_switch or (self.pair_info.loc[algo_order.pairInstrumentKey, 'auto_flag'] == False and self.pair_info.loc[algo_order.pairInstrumentKey, 'stop_flag'] == True):
                        print(f"cancel_algo_order: {(now_time - self.pair_info.loc[algo_order.pairInstrumentKey, 'satisfy_time']).total_seconds()}")
                        cancel_algo_order(self.aec, self.aec_pb_channel, self.strategy_name, self.aec_name, self.algo_od_mgr, algo_order)
                        self.algo_od_mgr.save_algo_order(self, algo_order)
                        self.pair_info.loc[algo_order.pairInstrumentKey, 'status'] = CommandType.CommandType_CANCEL
                        report_algo_order('cancel_algo_order', algo_order, self.strategy_name, self.larking, self.logger)
                    elif self.just_close_flag:
                        # 如果只平不开开关剩下则应该对于非平仓单进行撤单
                        if algo_order.ttOLSwitch or algo_order.ttOSSwitch or algo_order.mtOLSwitch or algo_order.mtOSSwitch:
                            print(f"cancel_algo_order4close: {(now_time - self.pair_info.loc[algo_order.pairInstrumentKey, 'satisfy_time']).total_seconds()}")
                            cancel_algo_order(self.aec, self.aec_pb_channel, self.strategy_name, self.aec_name, self.algo_od_mgr, algo_order)
                            self.algo_od_mgr.save_algo_order(self, algo_order)
                            self.pair_info.loc[algo_order.pairInstrumentKey, 'status'] = CommandType.CommandType_CANCEL
                            report_algo_order('cancel_algo_order4close', algo_order, self.strategy_name, self.larking, self.logger)
            # 如果资源用满,则考虑把最不赚钱的算法单进行撤单,这一块逻辑最后进行补充,如果资源用满应该有限平仓
            if len(pair_info_trading_1.index) >= self.max_algo_orders:
                # 如果很多平仓单了就不应该继续为了平仓而撤掉开仓单了
                # 如果资源用满,存在满足平仓条件但是没有被报单的对子,则最不赚钱的开仓单应撤单,这时不考虑移仓
                if len(pair_info_close_ready.index) > 0 and len(pair_info_trading_2.index) > 0 and close_count < self.max_algo_orders * 0.7:
                    algo_order = self.algo_od_mgr.strategy_order_id[pair_info_trading_2.iloc[-1]['strategy_order_id']]  # 这里有问题,如果这个单子本来就是平仓单
                    if hasattr(algo_order, 'operate_tag') and algo_order.operate_tag == 'Open':
                        if self.pair_info.loc[algo_order.pairInstrumentKey, 'auto_flag'] == True:
                    # if algo_order.pairInstrumentKey not in list(pair_info_close_ready.index):
                            cancel_algo_order(self.aec, self.aec_pb_channel, self.strategy_name, self.aec_name, self.algo_od_mgr, algo_order)
                            self.algo_od_mgr.save_algo_order(self, algo_order)
                            self.pair_info.loc[algo_order.pairInstrumentKey, 'status'] = CommandType.CommandType_CANCEL
                            # self.pair_info.to_csv(f"./pair_info/{self.strategy_name}.csv", index=True)
                            report_algo_order('4close_cancel_algo_order', algo_order, self.strategy_name, self.larking, self.logger)
                elif len(pair_info_ready.index) > 0 and pair_info_ready.iloc[0]['except_profit'] - pair_info_trading_1.iloc[-1]['except_profit'] > self.profitShiftPct:
                    algo_order = self.algo_od_mgr.strategy_order_id[pair_info_trading_1.iloc[-1]['strategy_order_id']]
                    if hasattr(algo_order, 'operate_tag') and algo_order.operate_tag == 'Open':
                        if self.pair_info.loc[algo_order.pairInstrumentKey, 'auto_flag'] == True:
                            cancel_algo_order(self.aec, self.aec_pb_channel, self.strategy_name, self.aec_name, self.algo_od_mgr, algo_order)
                            self.algo_od_mgr.save_algo_order(self, algo_order)
                            self.pair_info.loc[algo_order.pairInstrumentKey, 'status'] = CommandType.CommandType_CANCEL
                            report_algo_order('shift_cancel_algo_order', algo_order, self.strategy_name, self.larking, self.logger)
            print(f'on_timer-6: {(datetime.utcnow() - now_time).total_seconds() * 1000}')
            # 改参逻辑
            for strategy_order_id, algo_order in self.algo_od_mgr.strategy_order_id.items():
                if (now_time - self.pair_info.loc[algo_order.pairInstrumentKey, 'modify_time']).total_seconds() > self.modify_timespan:
                    if algo_order.orderStatus in [CommandType.CommandType_TRADING, CommandType.CommandType_MODIFIED, CommandType.CommandType_QUERIED, CommandType.CommandType_UPDATE]:
                        temp_pair_info = self.pair_info.loc[algo_order.pairInstrumentKey]
                        if temp_pair_info['active_liquid_status'] == 2 or temp_pair_info['passive_liquid_status'] == 2:
                            # 这时候需要更激进的平仓
                            modify_dict = self.algo_od_mgr.create_close_modify_dict(temp_pair_info, self.modify_shift_pct)
                        else:
                            # 这时候正常改参数
                            modify_dict = self.algo_od_mgr.create_modify_dict(self, temp_pair_info)
                        if self.just_close_flag or temp_pair_info['funding_time_qualified'] == False or temp_pair_info['unqualified_spread_flag'] == True:
                            modify_dict['ttOLSwitch'] = False
                            modify_dict['ttOSSwitch'] = False
                            modify_dict['mtOLSwitch'] = False
                            modify_dict['mtOSSwitch'] = False
                        modify_algo_order(self.aec, self.aec_pb_channel, self.strategy_name, self.aec_name, self.algo_od_mgr, algo_order, modify_dict)
                        self.algo_od_mgr.save_algo_order(self, algo_order)
                        self.pair_info.loc[algo_order.pairInstrumentKey, 'status'] = CommandType.CommandType_MODIFY
                        self.pair_info.loc[algo_order.pairInstrumentKey, 'modify_time'] = datetime.utcnow()
                        report_algo_order('modify_algo_order', algo_order, self.strategy_name, self.larking, self.logger)
            print(f'on_timer-7: {(datetime.utcnow() - now_time).total_seconds() * 1000}')
            # 检查敞口, 如果敞口出现问题需要播报,手动处理,暂不报单
            exposure_index = (abs(self.pair_info.loc[:, 'passiveRealPosition']) > 0) & (abs(self.pair_info.loc[:, 'activeRealPosition']) > 0) & (self.pair_info.loc[:, 'status'] != CommandType.CommandType_ERROR) & ((self.pair_info.loc[:, 'activeRealPosition'] * self.pair_info.loc[:, 'active_multiple'] + self.pair_info.loc[:, 'passiveRealPosition'] * self.pair_info.loc[:, 'passive_multiple']).abs() / self.pair_info.loc[:, 'active_multiple'] > 4 * self.pair_info.loc[:, 'ttTargetVolume'])
            exposure_index = (exposure_index == True) & ((self.pair_info.loc[:, 'activeRealPrice'] > 0) & (self.pair_info.loc[:, 'passiveRealPrice'] > 0))
            self.pair_info.loc[exposure_index, 'status'] = CommandType.CommandType_ERROR
            exposure_pair_info = self.pair_info.loc[exposure_index, :]
            if len(exposure_pair_info.index) > 0:
                for i in range(len(exposure_pair_info.index)):
                    temp_pair_info = exposure_pair_info.iloc[i]
                    if temp_pair_info['strategy_order_id'] in self.algo_od_mgr.strategy_order_id:
                        algo_order = self.algo_od_mgr.strategy_order_id[temp_pair_info['strategy_order_id']]  # 这里有问题,如果这个单子本来就是平仓单
                        cancel_algo_order(self.aec, self.aec_pb_channel, self.strategy_name, self.aec_name, self.algo_od_mgr, algo_order)
                        self.algo_od_mgr.save_algo_order(self, algo_order)
                        report_exposure_algo_order(algo_order, temp_pair_info, self.strategy_name, self.larking, self.logger)
            print(f'on_timer-8: {(datetime.utcnow() - now_time).total_seconds() * 1000}')
            # 定期读取手动指令文件,按照指令进行同步pair_info
            load_manual_pair_info(self)
            print(f'on_timer-9: {(datetime.utcnow() - now_time).total_seconds() * 1000}')
            # 存储pair_info
            self.pair_info.to_csv(f"./pair_info/{self.strategy_name}.csv", index=True)
            print(f'on_timer-10: {(datetime.utcnow() - now_time).total_seconds() * 1000}')

        except:
            self.error_flag = True
            report_error_flag(self.larking, self.logger, self.strategy_name)


ctx = CONTEXT()
if not ctx.error_params_set:
    # init strategy
    strategy_processer = StrategyProcesser(ctx)
    # start strategy thd
    strategy_processer.strategy_run()
    # start timer thd
    strategy_processer.timer_run()
    strategy_processer.dbp_run()
    strategy_processer.db_run()
    strategy_processer.aec_run()
    strategy_processer.utrade_run()
    strategy_processer.nano_run()
    print('==========================================All strategy threads started successfully, good luck==========================================')
    print('========================================================================================================================================')
    ctx.logger.save_info('log_info', '==========================================All strategy threads started successfully, good luck==========================================')
    ctx.logger.save_info('log_info', '========================================================================================================================================')
    while True:
        time.sleep(10)

else:
    print('==========================================error params set, check params==========================================')

