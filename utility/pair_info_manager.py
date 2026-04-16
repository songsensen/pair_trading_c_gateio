import numpy as np
import pandas as pd
from datetime import datetime
from datetime import timedelta
from utility.instrument_config import *
from utility.algo_data_struct import *
from utility.dataframe_utility import *
import os

def init_pair_info(ctx):
    # 分类insturment_key
    # pair_info = pd.DataFrame(data=[item.split('|') for item in ctx.pair_instrument_key_list],
    #                          index=ctx.pair_instrument_key_list,
    #                          columns=['active_instrument_key', 'passive_instrument_key'],
    #                          )
    pair_info = pd.DataFrame([], index=ctx.pair_instrument_key_list)
    pair_info.index.name = 'pair_instrument_key'
    # 赋值calculate_type
    for pair_instrument_key in pair_info.index:
        pair_info.loc[pair_instrument_key, 'status'] = CommandType.CommandType_READY
        pair_info.loc[pair_instrument_key, 'pairTotalVolume'] = 0
        pair_info.loc[pair_instrument_key, 'pairActiveTotalPrice'] = -1
        pair_info.loc[pair_instrument_key, 'pairPassiveTotalPrice'] = -1
        pair_info.loc[pair_instrument_key, 'positionValue'] = 0
        pair_info.loc[pair_instrument_key, 'activeRealPosition'] = np.nan
        pair_info.loc[pair_instrument_key, 'activeRealPrice'] = np.nan
        pair_info.loc[pair_instrument_key, 'passiveRealPosition'] = np.nan
        pair_info.loc[pair_instrument_key, 'passiveRealPrice'] = np.nan
        pair_info.loc[pair_instrument_key, 'activeFloatPnl'] = np.nan
        pair_info.loc[pair_instrument_key, 'activeLiquidPrice'] = np.nan
        pair_info.loc[pair_instrument_key, 'activeMarkPrice'] = np.nan
        pair_info.loc[pair_instrument_key, 'activeAdlRank'] = np.nan
        pair_info.loc[pair_instrument_key, 'passiveFloatPnl'] = np.nan
        pair_info.loc[pair_instrument_key, 'passiveLiquidPrice'] = np.nan
        pair_info.loc[pair_instrument_key, 'passiveMarkPrice'] = np.nan
        pair_info.loc[pair_instrument_key, 'passiveAdlRank'] = np.nan
        pair_info.loc[pair_instrument_key, 'expectProfitAdj'] = 1
        pair_info.loc[pair_instrument_key, 'float_pnl'] = np.nan
        pair_info.loc[pair_instrument_key, 'total_pnl'] = np.nan
        pair_info.loc[pair_instrument_key, 'ttFloatPNL'] = np.nan
        pair_info.loc[pair_instrument_key, 'ttTotalPNL'] = np.nan
        pair_info.loc[pair_instrument_key, 'mtFloatPNL'] = np.nan
        pair_info.loc[pair_instrument_key, 'mtTotalPNL'] = np.nan
        pair_info.loc[pair_instrument_key, 'active_liquid_status'] = 0  # 0可开可平,1只平不开,2强制平仓
        pair_info.loc[pair_instrument_key, 'passive_liquid_status'] = 0  # 0可开可平,1只平不开,2强制平仓
        pair_info.loc[pair_instrument_key, 'active_margin_status'] = 0  # 0可开可平,1只平不开,2强制平仓
        pair_info.loc[pair_instrument_key, 'passive_margin_status'] = 0  # 0可开可平,1只平不开,2强制平仓
        pair_info.loc[pair_instrument_key, 'limit_flag'] = False
        pair_info.loc[pair_instrument_key, 'error_flag'] = False
        pair_info.loc[pair_instrument_key, 'error_json'] = False
        # 分裂instrument_key
        insturment_key_split = pair_instrument_key.split('|')
        active_instrument_key = insturment_key_split[0]
        passive_instrument_key = insturment_key_split[1]
        # 赋值instrument_key
        pair_info.loc[pair_instrument_key, 'active_instrument_key'] = active_instrument_key
        pair_info.loc[pair_instrument_key, 'passive_instrument_key'] = passive_instrument_key
        # 有可能需要改, account_id生成逻辑
        pair_info.loc[pair_instrument_key, 'active_account_id'] = ctx.exchange_account_map[active_instrument_key.split('.')[0]]
        pair_info.loc[pair_instrument_key, 'passive_account_id'] = ctx.exchange_account_map[passive_instrument_key.split('.')[0]]
        active_instrument_config = get_instrument_config(active_instrument_key, ctx.instruments_config)
        passive_instrument_config = get_instrument_config(passive_instrument_key, ctx.instruments_config)
        # 赋值instrument_config
        pair_info.loc[pair_instrument_key, 'active_multiple'] = active_instrument_config['multiple']
        pair_info.loc[pair_instrument_key, 'passive_multiple'] = passive_instrument_config['multiple']
        pair_info.loc[pair_instrument_key, 'active_calculate_type'] = active_instrument_config['calculate_type']
        pair_info.loc[pair_instrument_key, 'passive_calculate_type'] = passive_instrument_config['calculate_type']
        pair_info.loc[pair_instrument_key, 'active_minmove'] = active_instrument_config['minmove']
        pair_info.loc[pair_instrument_key, 'passive_minmove'] = passive_instrument_config['minmove']
        pair_info.loc[pair_instrument_key, 'active_minvolume'] = active_instrument_config['minvolume']
        pair_info.loc[pair_instrument_key, 'passive_minvolume'] = passive_instrument_config['minvolume']
        pair_info.loc[pair_instrument_key, 'strategy_order_id'] = ''
        pair_info.loc[pair_instrument_key, 'ttTargetVolume'] = np.nan
        pair_info.loc[pair_instrument_key, 'mtTargetVolume'] = np.nan
        pair_info.loc[pair_instrument_key, 'maxVolume'] = np.nan
        pair_info.loc[pair_instrument_key, 'minVolume'] = np.nan
        pair_info.loc[pair_instrument_key, 'auto_flag'] = True
        pair_info.loc[pair_instrument_key, 'stop_flag'] = False
        pair_info.loc[pair_instrument_key, 'close_flag'] = False
        pair_info.loc[pair_instrument_key, 'profitSwitch'] = True
        pair_info.loc[pair_instrument_key, 'profitPct'] = ctx.profitPct
        pair_info.loc[pair_instrument_key, 'ttCLSwitch'] = True
        pair_info.loc[pair_instrument_key, 'ttCSSwitch'] = True
        pair_info.loc[pair_instrument_key, 'mtCLSwitch'] = True
        pair_info.loc[pair_instrument_key, 'mtCSSwitch'] = True
        pair_info.loc[pair_instrument_key, 'ttOLSwitch'] = True
        pair_info.loc[pair_instrument_key, 'ttOSSwitch'] = True
        pair_info.loc[pair_instrument_key, 'mtOLSwitch'] = True
        pair_info.loc[pair_instrument_key, 'mtOSSwitch'] = True

        pair_info.loc[pair_instrument_key, 'ttOLStartSpread'] = np.nan
        pair_info.loc[pair_instrument_key, 'ttOLEndSpread'] = np.nan
        pair_info.loc[pair_instrument_key, 'ttOLStartVolume'] = np.nan
        pair_info.loc[pair_instrument_key, 'ttOLEndVolume'] = np.nan
        pair_info.loc[pair_instrument_key, 'ttCLStartSpread'] = np.nan
        pair_info.loc[pair_instrument_key, 'ttCLEndSpread'] = np.nan
        pair_info.loc[pair_instrument_key, 'ttCLStartVolume'] = np.nan
        pair_info.loc[pair_instrument_key, 'ttCLEndVolume'] = np.nan
        pair_info.loc[pair_instrument_key, 'ttOSStartSpread'] = np.nan
        pair_info.loc[pair_instrument_key, 'ttOSEndSpread'] = np.nan
        pair_info.loc[pair_instrument_key, 'ttOSStartVolume'] = np.nan
        pair_info.loc[pair_instrument_key, 'ttOSEndVolume'] = np.nan
        pair_info.loc[pair_instrument_key, 'ttCSStartSpread'] = np.nan
        pair_info.loc[pair_instrument_key, 'ttCSEndSpread'] = np.nan
        pair_info.loc[pair_instrument_key, 'ttCSStartVolume'] = np.nan
        pair_info.loc[pair_instrument_key, 'ttCSEndVolume'] = np.nan

        pair_info.loc[pair_instrument_key, 'mtOLStartSpread'] = np.nan
        pair_info.loc[pair_instrument_key, 'mtOLEndSpread'] = np.nan
        pair_info.loc[pair_instrument_key, 'mtOLStartVolume'] = np.nan
        pair_info.loc[pair_instrument_key, 'mtOLEndVolume'] = np.nan
        pair_info.loc[pair_instrument_key, 'mtCLStartSpread'] = np.nan
        pair_info.loc[pair_instrument_key, 'mtCLEndSpread'] = np.nan
        pair_info.loc[pair_instrument_key, 'mtCLStartVolume'] = np.nan
        pair_info.loc[pair_instrument_key, 'mtCLEndVolume'] = np.nan
        pair_info.loc[pair_instrument_key, 'mtOSStartSpread'] = np.nan
        pair_info.loc[pair_instrument_key, 'mtOSEndSpread'] = np.nan
        pair_info.loc[pair_instrument_key, 'mtOSStartVolume'] = np.nan
        pair_info.loc[pair_instrument_key, 'mtOSEndVolume'] = np.nan
        pair_info.loc[pair_instrument_key, 'mtCSStartSpread'] = np.nan
        pair_info.loc[pair_instrument_key, 'mtCSEndSpread'] = np.nan
        pair_info.loc[pair_instrument_key, 'mtCSStartVolume'] = np.nan
        pair_info.loc[pair_instrument_key, 'mtCSEndVolume'] = np.nan

    pair_info['satisfy_time'] = datetime.utcnow() - timedelta(days=1)
    pair_info['modify_time'] = datetime.utcnow()
    return pair_info


def update_pair_info_by_kline_df(pair_info, kline_df):
    now_time = datetime.utcnow()
    pair_info = df_map(pair_info, kline_df, 'active_instrument_key', ['active_volume*close', 'active_volume', 'active_kline_count', 'active_close_high', 'active_close_low'], ['volume*close', 'volume', 'tradecount', 'closehigh', 'closelow'])
    pair_info = df_map(pair_info, kline_df, 'passive_instrument_key', ['passive_volume*close', 'passive_volume', 'passive_kline_count', 'passive_close_high', 'passive_close_low'], ['volume*close', 'volume', 'tradecount', 'closehigh', 'closelow'])
    idx1 = pair_info['active_calculate_type'] == 0
    idx2 = pair_info['active_calculate_type'] == 1
    pair_info.loc[idx1, 'active_amount'] = pair_info.loc[idx1, 'active_volume*close'] * pair_info.loc[idx1, 'active_multiple'] * 1440
    pair_info.loc[idx2, 'active_amount'] = pair_info.loc[idx2, 'active_volume'] * pair_info.loc[idx2, 'active_multiple'] * 1440
    idx1 = pair_info['passive_calculate_type'] == 0
    idx2 = pair_info['passive_calculate_type'] == 1
    pair_info.loc[idx1, 'passive_amount'] = pair_info.loc[idx1, 'passive_volume*close'] * pair_info.loc[idx1, 'passive_multiple'] * 1440
    pair_info.loc[idx2, 'passive_amount'] = pair_info.loc[idx2, 'passive_volume'] * pair_info.loc[idx2, 'passive_multiple'] * 1440
    return pair_info


def update_pair_info_by_spread_df(pair_info, spread_df, quantile_up, quantile_dn):
    # 计算统计值
    spread_df['active_depth_volume'] = (spread_df['activeBidVolume'] + spread_df['activeAskVolume']) / 2
    spread_df_stats = spread_df.groupby(spread_df.index).apply(lambda x: x[['spreadBidAsk', 'spreadBidBid', 'spreadAskBid', 'spreadAskAsk']].quantile(quantile_up))
    try:
        spread_df_stats.columns = ['spreadBidAskUQ', 'spreadBidBidUQ', 'spreadAskBidUQ', 'spreadAskAskUQ']
        spread_df_stats[['spreadBidAskDQ', 'spreadBidBidDQ', 'spreadAskBidDQ', 'spreadAskAskDQ']] = spread_df.groupby(spread_df.index).apply(lambda x: x[['spreadBidAsk', 'spreadBidBid', 'spreadAskBid', 'spreadAskAsk']].quantile(quantile_dn))
        spread_df_stats['spread_count'] = spread_df.groupby(spread_df.index).apply(lambda x: x[['generateTs']].count())
        spread_df_stats['active_depth_volume'] = spread_df.groupby(spread_df.index).apply(lambda x: x[['active_depth_volume']].mean())
        columns = ['spreadBidAskUQ', 'spreadBidAskDQ',
                   'spreadBidBidUQ', 'spreadBidBidDQ',
                   'spreadAskBidUQ', 'spreadAskBidDQ',
                   'spreadAskAskUQ', 'spreadAskAskDQ',
                   'spread_count', 'active_depth_volume']
        pair_info = df_map(pair_info, spread_df_stats, 'pair_instrument_key', columns, columns)
    except:
        spread_df.drop(labels='active_depth_volume', axis=1, inplace=True)
        return pair_info
    spread_df.drop(labels='active_depth_volume', axis=1, inplace=True)
    return pair_info


def update_pair_info_amount(pair_info, kline_df, max_amount, target_amount):
    min_amount = 25
    for pair_instrument_key in pair_info.index:
        if pair_instrument_key.split('|')[0] in kline_df.index and pair_instrument_key.split('|')[1] in kline_df.index:
            active_price = kline_df.loc[pair_instrument_key.split('|')[0]]['meanclose']
            active_multiple = pair_info.loc[pair_instrument_key]['active_multiple']
            active_minvolume = pair_info.loc[pair_instrument_key]['active_minvolume']
            passive_price = kline_df.loc[pair_instrument_key.split('|')[1]]['meanclose']
            passive_multiple = pair_info.loc[pair_instrument_key]['passive_multiple']
            passive_minvolume = pair_info.loc[pair_instrument_key]['passive_minvolume']
            active_amount = pair_info.loc[pair_instrument_key]['active_amount'] * 0.025
            passive_amount = pair_info.loc[pair_instrument_key]['passive_amount'] * 0.025
            a_ttTargetVolume = math.ceil(target_amount / active_price / active_multiple / active_minvolume) * active_minvolume
            a_mtTargetVolume = math.ceil(target_amount / active_price / active_multiple / active_minvolume) * active_minvolume
            p_ttTargetVolume = math.ceil(target_amount / passive_price / passive_multiple / passive_minvolume) * passive_minvolume * passive_multiple / active_multiple
            p_mtTargetVolume = math.ceil(target_amount / passive_price / passive_multiple / passive_minvolume) * passive_minvolume * passive_multiple / active_multiple
            a_maxVolume = math.ceil(min(max_amount, active_amount) / active_price / active_multiple / active_minvolume) * active_minvolume
            p_maxVolume = math.ceil(min(max_amount, passive_amount) / passive_price / passive_multiple / passive_minvolume) * passive_minvolume * passive_multiple / active_multiple

            a_minVolume = math.ceil(min(min_amount, active_amount) / active_price / active_multiple / active_minvolume) * active_minvolume
            p_minVolume = math.ceil(min(min_amount, passive_amount) / passive_price / passive_multiple / passive_minvolume) * passive_minvolume * passive_multiple / active_multiple

            temp = [max(a_ttTargetVolume, p_ttTargetVolume), max(a_mtTargetVolume, p_mtTargetVolume), min(a_maxVolume, p_maxVolume), max(a_minVolume, p_minVolume)]
            pair_info.loc[pair_instrument_key, ['ttTargetVolume', 'mtTargetVolume', 'maxVolume', 'minVolume']] = temp
            pair_info['maxVolume'] = pair_info.apply(lambda x: max(x['maxVolume'], abs(x['pairTotalVolume'])), axis=1)


    return pair_info

def reset_passive_price(pair_info):
    open_long_index = pair_info['pairTotalVolume'] < 0
    open_short_index = pair_info['pairTotalVolume'] > 0
    pair_info.loc[open_long_index, 'pairPassiveTotalPrice'] = pair_info.loc[open_long_index, ['pairPassiveTotalPrice', 'pairActiveTotalPrice']].min(axis=1)
    pair_info.loc[open_short_index, 'pairPassiveTotalPrice'] = pair_info.loc[open_short_index, ['pairPassiveTotalPrice', 'pairActiveTotalPrice']].max(axis=1)
    return pair_info


def update_pair_info_by_last_spread_df(pair_info, last_spread_df):
    columns1 = ['spreadBidAsk', 'spreadBidBid',
                'spreadAskBid', 'spreadAskAsk',
                'spreadBidAskTema', 'spreadBidBidTema',
                'spreadAskBidTema', 'spreadAskAskTema',
                'activeFundingRate', 'passiveFundingRate',
                'activeFundingRateTime','passiveFundingRateTime',
                'activePriceTema', 'passivePriceTema',
                'lastGenerateTS'
                ]
    columns2 = ['sba', 'sbb',
                'sab', 'saa',
                'sbat', 'sbbt',
                'sabt', 'saat',
                'afr', 'pfr',
                'aft', 'pft',
                'apt', 'ppt',
                'gts']
    # 计算统计值
    pair_info = df_map(pair_info, last_spread_df, 'pair_instrument_key', columns1, columns2)
    return pair_info

    # exchId: BINANCE,
    # instType:InstType_USDT_SWAP,
    # strategyId:sss_test,
    # direction:Direction_LONG,
    # volume:36.000000,
    # maintMargin:0.000000,
    # avgPrice:2.382135,
    # unrealizedPnl:1.244376,
    # liquidPrice:0.000000,
    # markPrice:0.000000,
    # adlQuantile:0.000000,
    # apiSourceEnum:ApiSource_WEBSOCKET,
    # updateTime:1680591602431811


def update_pair_info_on_position(pair_info, position, instTypeMap, exchTypeMap):
    exchange = exchTypeMap[position.exchangeTypeEnum]
    instrument_type = instTypeMap[position.instTypeEnum]
    instrument = position.instId
    instrument_key = f'{exchange}.{instrument_type}.{instrument}'
    active_index = pair_info.loc[:, 'active_instrument_key'] == instrument_key
    passive_index = pair_info.loc[:, 'passive_instrument_key'] == instrument_key
    if position.direction == 1:
        volume = position.volume
    elif position.direction == 2:
        volume = -position.volume
    else:
        volume = 0
    pair_info.loc[active_index, ['activeRealPosition', 'activeRealPrice', 'activeFloatPnl', 'activeLiquidPrice', 'activeMarkPrice', 'activeAdlRank']] = [volume, position.avgPrice, position.unrealizedPnl, position.liquidPrice, position.markPrice, position.adlQuantile]
    pair_info.loc[passive_index, ['passiveRealPosition', 'passiveRealPrice', 'passiveFloatPnl', 'passiveLiquidPrice', 'passiveMarkPrice', 'passiveAdlRank']] = [volume, position.avgPrice, position.unrealizedPnl, position.liquidPrice, position.markPrice, position.adlQuantile]
    return pair_info


def liquid_check(pair_info, position, instTypeMap, exchTypeMap):
    exchange = exchTypeMap[position.exchangeTypeEnum]
    instrument_type = instTypeMap[position.instTypeEnum]
    instrument = position.instId
    instrument_key = f'{exchange}.{instrument_type}.{instrument}'
    if position.liquidPrice > 0 and position.markPrice > 0:
        if abs(position.liquidPrice/position.markPrice-1) < 0.3:
            pair_info.loc[pair_info['active_instrument_key'] == instrument_key, 'active_liquid_status'] = 2
            pair_info.loc[pair_info['passive_instrument_key'] == instrument_key, 'passive_liquid_status'] = 2
            print(f'liquid_check=2:{instrument_key} liquidPrice:{position.liquidPrice} markPrice:{position.markPrice}')

        elif abs(position.liquidPrice/position.markPrice-1) < 0.6:
            pair_info.loc[pair_info['active_instrument_key'] == instrument_key, 'active_liquid_status'] = 1
            pair_info.loc[pair_info['passive_instrument_key'] == instrument_key, 'passive_liquid_status'] = 1
            print(f'liquid_check=1:{instrument_key} liquidPrice:{position.liquidPrice} markPrice:{position.markPrice}')
        else:
            pair_info.loc[pair_info['active_instrument_key'] == instrument_key, 'active_liquid_status'] = 0
            pair_info.loc[pair_info['passive_instrument_key'] == instrument_key, 'passive_liquid_status'] = 0
    else:
        pair_info.loc[pair_info['active_instrument_key'] == instrument_key, 'active_liquid_status'] = 0
        pair_info.loc[pair_info['passive_instrument_key'] == instrument_key, 'passive_liquid_status'] = 0


def load_pair_info(ctx, reset_volume_flag):
    update_columns = ['status', 'pairTotalVolume', 'pairActiveTotalPrice', 'pairPassiveTotalPrice', 'float_pnl', 'total_pnl',
                      'active_liquid_status', 'passive_liquid_status', 'active_margin_status', 'passive_margin_status', 'limit_flag', 'error_flag', 'error_json',
                      'ttFloatPNL', 'ttTotalPNL', 'mtFloatPNL', 'mtTotalPNL', 'close_flag', 'stop_flag']
    if not reset_volume_flag:
        # 不重置volume时, load上次的
        update_columns = update_columns + ['maxVolume']
        update_columns = update_columns + ['ttOLStartVolume', 'ttOLEndVolume', 'ttCLStartVolume', 'ttCLEndVolume']
        update_columns = update_columns + ['ttOSStartVolume', 'ttOSEndVolume', 'ttCSStartVolume', 'ttCSEndVolume']
        update_columns = update_columns + ['mtOLStartVolume', 'mtOLEndVolume', 'mtCLStartVolume', 'mtCLEndVolume']
        update_columns = update_columns + ['mtOSStartVolume', 'mtOSEndVolume', 'mtCSStartVolume', 'mtCSEndVolume']
    update_columns_1 = ['auto_flag', 'profitSwitch', 'maxVolume']
    update_columns_1 = update_columns_1 + ['ttCLSwitch', 'ttCSSwitch', 'mtCLSwitch', 'mtCSSwitch', 'ttOLSwitch', 'ttOSSwitch', 'mtOLSwitch', 'mtOSSwitch']
    update_columns_1 = update_columns_1 + ['ttOLStartSpread', 'ttOLEndSpread', 'ttOLStartVolume', 'ttOLEndVolume', 'ttCLStartSpread', 'ttCLEndSpread', 'ttCLStartVolume', 'ttCLEndVolume']
    update_columns_1 = update_columns_1 + ['ttOSStartSpread', 'ttOSEndSpread', 'ttOSStartVolume', 'ttOSEndVolume', 'ttCSStartSpread', 'ttCSEndSpread', 'ttCSStartVolume', 'ttCSEndVolume']
    update_columns_1 = update_columns_1 + ['mtOLStartSpread', 'mtOLEndSpread', 'mtOLStartVolume', 'mtOLEndVolume', 'mtCLStartSpread', 'mtCLEndSpread', 'mtCLStartVolume', 'mtCLEndVolume']
    update_columns_1 = update_columns_1 + ['mtOSStartSpread', 'mtOSEndSpread', 'mtOSStartVolume', 'mtOSEndVolume', 'mtCSStartSpread', 'mtCSEndSpread', 'mtCSStartVolume', 'mtCSEndVolume']
    old_pair_info = pd.read_csv(f"./pair_info/{ctx.strategy_name}.csv", index_col='pair_instrument_key')
    update_columns_ = [item for item in list(old_pair_info.columns) if item in update_columns]
    update_columns_1_ = [item for item in list(old_pair_info.columns) if item in update_columns_1]
    for pair_instrument_key in old_pair_info.index:
        if pair_instrument_key in ctx.pair_info.index:
            ctx.pair_info.loc[pair_instrument_key, update_columns_] = old_pair_info.loc[pair_instrument_key, update_columns_]
            if not old_pair_info.loc[pair_instrument_key, 'auto_flag']:
                # 手动模式同步参数
                ctx.pair_info.loc[pair_instrument_key, update_columns_1_] = old_pair_info.loc[pair_instrument_key, update_columns_1_]
        else:
            ctx.pair_info.loc[pair_instrument_key, update_columns_] = old_pair_info.loc[pair_instrument_key, update_columns_]
            if not old_pair_info.loc[pair_instrument_key, 'auto_flag']:
                # 手动模式同步参数
                ctx.pair_info.loc[pair_instrument_key, update_columns_1_] = old_pair_info.loc[pair_instrument_key, update_columns_1_]
    ctx.pair_info['maxVolume'] = ctx.pair_info.apply(lambda x: max(x['maxVolume'], abs(x['pairTotalVolume'])), axis=1)

def load_manual_pair_info(ctx):
    if os.path.exists(f"./pair_command/{ctx.strategy_name}_command.csv"):
        load_pair_info = pd.read_csv(f"./pair_command/{ctx.strategy_name}_command.csv", index_col='pair_instrument_key')
        manual_pair_info = load_pair_info.loc[load_pair_info['auto_flag'] == False, :]
        auto_pair_info = load_pair_info.loc[load_pair_info['auto_flag'] == True, :]
        if len(manual_pair_info.index) > 0:
            update_columns = ['auto_flag', 'stop_flag', 'close_flag', 'profitSwitch', 'profitPct']
            update_columns = update_columns + ['ttCLSwitch', 'ttCSSwitch', 'mtCLSwitch', 'mtCSSwitch', 'ttOLSwitch', 'ttOSSwitch', 'mtOLSwitch', 'mtOSSwitch']
            update_columns = update_columns + ['ttOLStartSpread', 'ttOLEndSpread', 'ttOLStartVolume', 'ttOLEndVolume', 'ttCLStartSpread', 'ttCLEndSpread', 'ttCLStartVolume', 'ttCLEndVolume']
            update_columns = update_columns + ['ttOSStartSpread', 'ttOSEndSpread', 'ttOSStartVolume', 'ttOSEndVolume', 'ttCSStartSpread', 'ttCSEndSpread', 'ttCSStartVolume', 'ttCSEndVolume']
            update_columns = update_columns + ['mtOLStartSpread', 'mtOLEndSpread', 'mtOLStartVolume', 'mtOLEndVolume', 'mtCLStartSpread', 'mtCLEndSpread', 'mtCLStartVolume', 'mtCLEndVolume']
            update_columns = update_columns + ['mtOSStartSpread', 'mtOSEndSpread', 'mtOSStartVolume', 'mtOSEndVolume', 'mtCSStartSpread', 'mtCSEndSpread', 'mtCSStartVolume', 'mtCSEndVolume']
            for pair_instrument_key in manual_pair_info.index:
                if pair_instrument_key in ctx.pair_info.index:
                    if ctx.pair_info.loc[pair_instrument_key, 'status'] in [CommandType.CommandType_READY, CommandType.CommandType_ERROR, CommandType.CommandType_FINISHED, CommandType.CommandType_CANCELED]:
                        # 完结状态可以更改pairTotalVolume等结果
                        ctx.pair_info.loc[pair_instrument_key, ['pairTotalVolume', 'pairActiveTotalPrice', 'pairPassiveTotalPrice']] = manual_pair_info.loc[pair_instrument_key, ['pairTotalVolume', 'pairActiveTotalPrice', 'pairPassiveTotalPrice']]
                    # if ctx.pair_info.loc[pair_instrument_key, 'status'] in [CommandType.CommandType_ERROR]:
                    #     # 只有在error状态下才会做状态覆盖
                    #     ctx.pair_info.loc[pair_instrument_key, ['status']] = manual_pair_info.loc[pair_instrument_key, ['status']]
                    # 无论是否完结都可以更改以下字段
                    ctx.pair_info.loc[pair_instrument_key, update_columns] = manual_pair_info.loc[pair_instrument_key, update_columns]
        if len(auto_pair_info.index) > 0:
            for pair_instrument_key in auto_pair_info.index:
                if pair_instrument_key in ctx.pair_info.index:
                    ctx.pair_info.loc[pair_instrument_key, ['auto_flag', 'stop_flag', 'close_flag', 'profitSwitch']] = auto_pair_info.loc[pair_instrument_key, ['auto_flag', 'stop_flag', 'close_flag', 'profitSwitch']]
        os.remove(f"./pair_command/{ctx.strategy_name}.csv")


def calculate_pair_order_params(pair_info, open_max_fundingrate: float=0.015):
    # 自动模式下的参数计算
    auto_index = pair_info['auto_flag'] == True
    pair_info.loc[auto_index, 'ttOLStartSpread'] = pair_info.loc[auto_index, 'tt_except_open_long_spread']
    pair_info.loc[auto_index, 'ttOLEndSpread'] = pair_info.loc[auto_index, 'tt_except_open_long_spread'] - 0.000005
    pair_info.loc[auto_index, 'ttOLStartVolume'] = 0
    pair_info.loc[auto_index, 'ttOLEndVolume'] = -pair_info.loc[auto_index, 'maxVolume']  # max_volume需要处理, 现在没有配置到pair_info里面

    pair_info.loc[auto_index, 'ttCLStartSpread'] = pair_info.loc[auto_index, 'tt_except_open_short_spread_q'] - pair_info.loc[auto_index, 'adj_profit']
    pair_info.loc[auto_index, 'ttCLEndSpread'] = pair_info.loc[auto_index, 'tt_except_open_short_spread_q'] + 0.000005 - pair_info.loc[auto_index, 'adj_profit']
    pair_info.loc[auto_index, 'ttCLStartVolume'] = -pair_info.loc[auto_index, 'maxVolume']
    pair_info.loc[auto_index, 'ttCLEndVolume'] = 0

    pair_info.loc[auto_index, 'ttOSStartSpread'] = pair_info.loc[auto_index, 'tt_except_open_short_spread']
    pair_info.loc[auto_index, 'ttOSEndSpread'] = pair_info.loc[auto_index, 'tt_except_open_short_spread'] + 0.000005
    pair_info.loc[auto_index, 'ttOSStartVolume'] = 0
    pair_info.loc[auto_index, 'ttOSEndVolume'] = pair_info.loc[auto_index, 'maxVolume']  # max_volume需要处理, 现在没有配置到pair_info里面

    pair_info.loc[auto_index, 'ttCSStartSpread'] = pair_info.loc[auto_index, 'tt_except_open_long_spread_q'] + pair_info.loc[auto_index, 'adj_profit']
    pair_info.loc[auto_index, 'ttCSEndSpread'] = pair_info.loc[auto_index, 'tt_except_open_long_spread_q'] - 0.000005 + pair_info.loc[auto_index, 'adj_profit']
    pair_info.loc[auto_index, 'ttCSStartVolume'] = pair_info.loc[auto_index, 'maxVolume']
    pair_info.loc[auto_index, 'ttCSEndVolume'] = 0

    pair_info.loc[auto_index, 'mtOLStartSpread'] = pair_info.loc[auto_index, 'mt_except_open_long_spread']
    pair_info.loc[auto_index, 'mtOLEndSpread'] = pair_info.loc[auto_index, 'mt_except_open_long_spread'] - 0.000005
    pair_info.loc[auto_index, 'mtOLStartVolume'] = 0
    pair_info.loc[auto_index, 'mtOLEndVolume'] = -pair_info.loc[auto_index, 'maxVolume']  # max_volume需要处理, 现在没有配置到pair_info里面

    pair_info.loc[auto_index, 'mtCLStartSpread'] = pair_info.loc[auto_index, 'mt_except_open_short_spread_q'] - pair_info.loc[auto_index, 'adj_profit']
    pair_info.loc[auto_index, 'mtCLEndSpread'] = pair_info.loc[auto_index, 'mt_except_open_short_spread_q'] + 0.000005 - pair_info.loc[auto_index, 'adj_profit']
    pair_info.loc[auto_index, 'mtCLStartVolume'] = -pair_info.loc[auto_index, 'maxVolume']
    pair_info.loc[auto_index, 'mtCLEndVolume'] = 0

    pair_info.loc[auto_index, 'mtOSStartSpread'] = pair_info.loc[auto_index, 'mt_except_open_short_spread']
    pair_info.loc[auto_index, 'mtOSEndSpread'] = pair_info.loc[auto_index, 'mt_except_open_short_spread'] + 0.000005
    pair_info.loc[auto_index, 'mtOSStartVolume'] = 0
    pair_info.loc[auto_index, 'mtOSEndVolume'] = pair_info.loc[auto_index, 'maxVolume']  # max_volume需要处理, 现在没有配置到pair_info里面

    pair_info.loc[auto_index, 'mtCSStartSpread'] = pair_info.loc[auto_index, 'mt_except_open_long_spread_q'] + pair_info.loc[auto_index, 'adj_profit']
    pair_info.loc[auto_index, 'mtCSEndSpread'] = pair_info.loc[auto_index, 'mt_except_open_long_spread_q'] - 0.000005 + pair_info.loc[auto_index, 'adj_profit']
    pair_info.loc[auto_index, 'mtCSStartVolume'] = pair_info.loc[auto_index, 'maxVolume']
    pair_info.loc[auto_index, 'mtCSEndVolume'] = 0

    OS_true = pair_info.loc[auto_index, 'mt_except_open_short_spread'] > 0.0
    OL_true = pair_info.loc[auto_index, 'mt_except_open_long_spread'] < -0.0

    close_flag = pair_info.loc[auto_index, 'close_flag'] == False

    pair_info.loc[auto_index, 'ttOSSwitch'] = False
    pair_info.loc[auto_index, 'mtOSSwitch'] = False
    pair_info.loc[auto_index, 'ttOLSwitch'] = False
    pair_info.loc[auto_index, 'mtOLSwitch'] = False

    pair_info.loc[auto_index & OS_true & close_flag, 'ttOSSwitch'] = True
    pair_info.loc[auto_index & OS_true & close_flag, 'mtOSSwitch'] = True
    pair_info.loc[auto_index & OL_true & close_flag, 'ttOLSwitch'] = True
    pair_info.loc[auto_index & OL_true & close_flag, 'mtOLSwitch'] = True

    pair_info.loc[auto_index, 'ttCLSwitch'] = True
    pair_info.loc[auto_index, 'ttCSSwitch'] = True
    pair_info.loc[auto_index, 'mtCLSwitch'] = True
    pair_info.loc[auto_index, 'mtCSSwitch'] = True

    manual_index = pair_info['auto_flag'] == False
    pair_info.loc[manual_index, 'ttOLSwitch'] = False
    pair_info.loc[manual_index, 'ttOSSwitch'] = False
    pair_info.loc[manual_index, 'ttCLSwitch'] = False
    pair_info.loc[manual_index, 'ttCSSwitch'] = False

    # funding过大限制开仓
    funding_limit_index = (pair_info.loc[:, 'activeFundingRate'].abs() > open_max_fundingrate) | (pair_info.loc[:, 'passiveFundingRate'].abs() > open_max_fundingrate)
    pair_info.loc[funding_limit_index, 'ttOLSwitch'] = False
    pair_info.loc[funding_limit_index, 'ttOSSwitch'] = False
    pair_info.loc[funding_limit_index, 'mtOLSwitch'] = False
    pair_info.loc[funding_limit_index, 'mtOSSwitch'] = False

    # 限制开仓, 这个和是否手动没有关系
    restrict_index = (pair_info.loc[:, 'active_liquid_status'] > 0) | (pair_info.loc[:, 'passive_liquid_status'] > 0) | (pair_info.loc[:, 'active_margin_status'] > 0) | (pair_info.loc[:, 'passive_margin_status'] > 0)
    pair_info.loc[restrict_index, 'ttOLSwitch'] = False
    pair_info.loc[restrict_index, 'ttOSSwitch'] = False
    pair_info.loc[restrict_index, 'mtOLSwitch'] = False
    pair_info.loc[restrict_index, 'mtOSSwitch'] = False
    return pair_info
# def update_pair_info_by_balance(pair_info, balance, instTypeMap, exchTypeMap):
#     exchange = exchTypeMap[balance.exchangeTypeEnum]
#     instrument_type = instTypeMap[balance.instTypeEnum]
#
#     pass
#     # [Balance]exchId:BINANCE,
#     # instType:InstType_USDT_SWAP,
#     # strategyId:sss_test,
#     # currency:USDT,
#     # total:283.547521,
#     # available:283.547521,
#     # unrealizedPnl:0.000000,
#     # frozen:0.000000,
#     # apiSourceEnum:ApiSource_WEBSOCKET,
#     # updateTime:1680591602431797
#
#
# def update_pair_info_by_position(pair_info, position, instTypeMap, exchTypeMap):
#     exchange = exchTypeMap[position.exchangeTypeEnum]
#     instrument_type = instTypeMap[position.instTypeEnum]
#     instrument = position.instId
#     instrument_key = f'{exchange}.{instrument_type}.{instrument}'
#     # 需要赋值, 主被动腿的position, avgPrice, unrealizedPnl, liquidPrice, adlQuantile, updateTime
#     if position.direction == 1:
#         ps = position.volume
#     elif position.direction == 2:
#         ps = -position.volume
#     else:
#         ps = 0
#     position_dict = {instrument_key: {'position': ps, '','','',}}
#
#     last_spread_df = pd.DataFrame(last_spread_dict).transpose()
#     last_spread_df['generateTs'] = last_spread_df['generateTs'].apply(lambda x: datetime.fromtimestamp(x / 1000000))
#     last_spread_df.index.name = 'pair_instrument_key'
#     pass
    # [Position]
    # exchId: BINANCE,
    # instType:InstType_USDT_SWAP,
    # strategyId:sss_test,
    # direction:Direction_LONG,
    # volume:36.000000,
    # maintMargin:0.000000,
    # avgPrice:2.382135,
    # unrealizedPnl:1.244376,
    # liquidPrice:0.000000,
    # markPrice:0.000000,
    # adlQuantile:0.000000,
    # apiSourceEnum:ApiSource_WEBSOCKET,
    # updateTime:1680591602431811


    # exchangeTypeEnum : ExchangeType = ExchangeType.ExchangeType_MIN
    # instTypeEnum : InstType = InstType.InstType_MIN

# @dataclass
# class Balance(OM_Base):
#     currency : str = ""                             #币种
#     available : float = 0.0                         #可用数量
#     frozen : float = 0.0                            #冻结数量
#     unrealizedPnl : float = 0.0                     #未实现利润
#     total : float = 0.0                             #总量
#     apiSourceEnum : ApiSource = ApiSource.ApiSource_MIN       #触发推送的来源
#     updateTime : int = 0                            #更新时戳 16位unix时戳

# class Position(OM_Base):
#     instId : str = ""                               #交易对
#     direction : Direction = Direction.Direction_MIN           #方向：多，空
#     volume : float = 0.0                            #持仓数量
#     maintMargin: float = 0.0                        #维持保证金
#     unrealizedPnl : float = 0.0                     #未实现pnl
#     avgPrice : float = 0.0                          #成交均价
#     liquidPrice : float = 0.0                       #清仓均价
#     markPrice : float = 0.0                         #标记价格
#     adlQuantile : float = 0.0                       #adl排名
#     apiSourceEnum : ApiSource = ApiSource.ApiSource_MIN       #触发推送的来源
#     updateTime: int = 0                             #更新时戳 16位unix时戳