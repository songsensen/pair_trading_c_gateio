from datetime import datetime
from datetime import timedelta
import pandas as pd
import os

def load_kline_dbp_by_update_period_hours(data_path, update_period_hours):
    data = pd.DataFrame()
    data_files = os.listdir(data_path)
    file_stmtime_map = {}
    for file in data_files:
        if (file.split('.')[-1] != 'csv'):
            continue
        if (datetime.utcnow() - datetime.strptime(file.split('.')[0].split('_')[-1], '%Y%m%d%H%M')).total_seconds() > 60 * 60 * (update_period_hours + 1):
            continue
        file_stmtime_map[os.stat(f'{data_path}/{file}').st_mtime] = file
    for stmtime in file_stmtime_map:
        if stmtime == max(file_stmtime_map):
            continue
        temp = pd.read_csv(f"{data_path}/{file_stmtime_map[stmtime]}")
        if temp.shape[0] > 0:
            data = pd.concat([data, temp], axis=0, ignore_index=True)
    return data


def update_kline_df_by_increment(ctx, now_time, hours):
    nowtime = datetime.utcnow()
    start_time_raw = now_time - timedelta(hours=hours)
    end_time = now_time
    start_time = ctx.last_update_kline_df_time - timedelta(minutes=2.0)
    
    increment_kline_df = ctx.dolphinobj.load_kline(ctx.instrument_key_list, ctx.exch_id_list, ctx.inst_type_list, ctx.inst_id_list, start_time, end_time)
    print(f'Kline update kline_df: {increment_kline_df.tail()}')
    print((datetime.utcnow()-nowtime).total_seconds())
    increment_kline_df['volume*close'] = increment_kline_df['totalVolume'] * increment_kline_df['closePrice']
    increment_kline_df['iftrade'] = increment_kline_df['totalVolume'] > 0
    
    kline_df = ctx.kline_df_all.append(increment_kline_df)
    kline_df.drop_duplicates(subset=['exchId','instType','instId','ts'], inplace=True)
    kline_df = kline_df[kline_df['ts'] > start_time_raw]        
    
    kline_df_out = kline_df.groupby(kline_df.index).apply(lambda x: x[['volume*close']].sum()) / (ctx.kline_df_update_period * 60)
    kline_df_out['volume'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['totalVolume']].sum()) / (ctx.kline_df_update_period * 60)
    kline_df_out['count'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['closePrice']].count())
    kline_df_out['tradecount'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['iftrade']].sum())
    kline_df_out['meanclose'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['closePrice']].mean())
    kline_df_out['closehigh'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['closePrice']].max())
    kline_df_out['closelow'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['closePrice']].min())
    kline_df_out.index.name = 'instrument_key'
    return kline_df_out, kline_df

def update_kline_df(ctx, now_time, hours):
    nowtime = datetime.utcnow()
    kline_df = ctx.dolphinobj.load_kline(ctx.instrument_key_list, ctx.exch_id_list, ctx.inst_type_list, ctx.inst_id_list, now_time - timedelta(hours=hours), now_time)
    print(f'Kline update kline_df: {kline_df.tail()}')
    print((datetime.utcnow()-nowtime).total_seconds())
    kline_df['volume*close'] = kline_df['totalVolume'] * kline_df['closePrice']
    kline_df['iftrade'] = kline_df['totalVolume'] > 0
    kline_df_out = kline_df.groupby(kline_df.index).apply(lambda x: x[['volume*close']].sum()) / (ctx.kline_df_update_period * 60)
    kline_df_out['volume'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['totalVolume']].sum()) / (ctx.kline_df_update_period * 60)
    kline_df_out['count'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['closePrice']].count())
    kline_df_out['tradecount'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['iftrade']].sum())
    kline_df_out['meanclose'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['closePrice']].mean())
    kline_df_out['closehigh'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['closePrice']].max())
    kline_df_out['closelow'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['closePrice']].min())
    kline_df_out.index.name = 'instrument_key'
    return kline_df_out, kline_df

def update_kline_df_(ctx, kline_df):
    if len(kline_df.index) > 0:
        kline_df_out = kline_df.groupby(kline_df.index).apply(lambda x: x[['volume*close']].sum()) / (ctx.kline_df_update_period * 60)
        kline_df_out['volume'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['totalVolume']].sum()) / (ctx.kline_df_update_period * 60)
        kline_df_out['count'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['closePrice']].count())
        kline_df_out['tradecount'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['iftrade']].sum())
        kline_df_out['meanclose'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['closePrice']].mean())
        kline_df_out['closehigh'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['closePrice']].max())
        kline_df_out['closelow'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['closePrice']].min())
        kline_df_out.index.name = 'instrument_key'
    else:
        kline_df_out = pd.DataFrame(columns=['instrument_key', 'volume*close', 'volume', 'count', 'tradecount', 'meanclose', 'closehigh', 'closelow'])
        kline_df_out.set_index("instrument_key", inplace=True, drop=True)
        kline_df_out.index.name = 'instrument_key'
    return kline_df_out

def update_kline_df_redis(kline_df, db_data_list, kline_df_update_period):
    now_time = datetime.utcnow()
    # 处理数据
    temp_df = pd.DataFrame(db_data_list)
    temp_df = temp_df[['exchId', 'instType', 'instId', 'ts', 'isFinished', 'totalVolume', 'totalAmount', 'avgPrice', 'closePrice']]
    temp_df["instrument_key"] = temp_df["exchId"].map(str) + '.' + temp_df["instType"] + '.' + temp_df["instId"]
    temp_df.set_index('instrument_key', inplace=True, drop=True)
    # temp_df[['totalVolume', 'totalAmount', 'avgPrice', 'closePrice']] = pd.to_numeric(temp_df[['totalVolume', 'totalAmount', 'avgPrice', 'closePrice']])
    temp_df[['totalVolume', 'totalAmount', 'avgPrice', 'closePrice']] = temp_df[['totalVolume', 'totalAmount', 'avgPrice', 'closePrice']].apply(pd.to_numeric)
    temp_df['volume*close'] = temp_df['totalVolume'] * temp_df['closePrice']
    temp_df['iftrade'] = temp_df['totalVolume'] > 0
    temp_df['ts'] = pd.to_datetime(temp_df['ts'], unit='us')
    # 删除
    kline_df = kline_df[kline_df['ts'] > now_time - timedelta(hours=kline_df_update_period)]
    # 插入
    kline_df = pd.concat([kline_df, temp_df], axis=0)
    return kline_df

def update_kline_df_out_redis(kline_df, ctx):
    kline_df_out = kline_df.groupby(kline_df.index).apply(lambda x: x[['volume*close']].sum()) / (ctx.kline_df_update_period * 60)
    kline_df_out['volume'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['totalVolume']].sum()) / (ctx.kline_df_update_period * 60)
    # kline_df_out = kline_df.groupby(kline_df.index).apply(lambda x: x[['volume*close']].sum()) / (24 * 60)
    # kline_df_out['volume'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['totalVolume']].sum()) / (24 * 60)
    kline_df_out['count'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['closePrice']].count())
    kline_df_out['tradecount'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['iftrade']].sum())
    kline_df_out['meanclose'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['closePrice']].mean())
    kline_df_out['closehigh'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['closePrice']].max())
    kline_df_out['closelow'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['closePrice']].min())
    kline_df_out.index.name = 'instrument_key'
    return kline_df_out

def init_kline_df(ctx):
    kline_df = pd.DataFrame(columns=['exchId', 'instType', 'instId', 'ts', 'isFinished', 'totalVolume', 'totalAmount', 'avgPrice', 'closePrice'])
    kline_df["instrument_key"] = kline_df["exchId"].map(str) + '.' + kline_df["instType"] + '.' + kline_df["instId"]
    kline_df['volume*close'] = kline_df['totalVolume'] * kline_df['closePrice']
    kline_df['iftrade'] = kline_df['totalVolume'] > 0
    kline_df.set_index("instrument_key", inplace=True, drop=True)
    if len(kline_df.index) > 0:
        kline_df_out = kline_df.groupby(kline_df.index).apply(lambda x: x[['volume*close']].sum()) / (ctx.kline_df_update_period * 60)
        kline_df_out['volume'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['totalVolume']].sum()) / (ctx.kline_df_update_period * 60)
        kline_df_out['count'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['closePrice']].count())
        kline_df_out['tradecount'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['iftrade']].sum())
        kline_df_out['meanclose'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['closePrice']].mean())
        kline_df_out['closehigh'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['closePrice']].max())
        kline_df_out['closelow'] = kline_df.groupby(kline_df.index).apply(lambda x: x[['closePrice']].min())
        kline_df_out.index.name = 'instrument_key'
    else:
        kline_df_out = pd.DataFrame(columns=['instrument_key', 'volume*close', 'volume', 'count', 'tradecount', 'meanclose', 'closehigh', 'closelow'])
        kline_df_out.set_index("instrument_key", inplace=True, drop=True)
        kline_df_out.index.name = 'instrument_key'
    return kline_df_out, kline_df

def init_spread_df(ctx):
    spread_df = pd.DataFrame(columns=['topic', 'generateTs', 'spreadBidAsk', 'spreadBidBid', 'spreadAskBid', 'spreadAskAsk', 'spreadBidAskTema', 'spreadBidBidTema', 'spreadAskBidTema', 'spreadAskAskTema', 'activeFundingRate', 'passiveFundingRate', 'activeBidVolume', 'activeAskVolume', 'passiveBidVolume', 'passiveAskVolume'])
    spread_df.set_index("topic", inplace=True, drop=True)
    spread_df.index.name = 'pair_instrument_key'
    return spread_df

def update_spread_df(spread_df, spread_list, spread_df_update_period):
    now_time = datetime.utcnow()
    # 处理数据
    if len(spread_list) > 0:
        temp_df = pd.DataFrame(spread_list).set_index('topic')
        # temp_df = temp_df[['gts', 'sba', 'sbb', 'sab', 'saa', 'sbat', 'sbbt', 'sabt', 'saat', 'afr', 'pfr']]
        temp_df = temp_df[
            ['gts', 'sba', 'sbb', 'sab', 'saa', 'sbat', 'sbbt', 'sabt', 'saat', 'afr', 'pfr', 'abv1', 'aav1', 'pbv1', 'pav1']]
        temp_df.columns = spread_df.columns
        temp_df.index.name = 'pair_instrument_key'
        temp_df['generateTs'] = temp_df['generateTs'].apply(lambda x: datetime.fromtimestamp(x / 1000000))
        # 删除
        spread_df = spread_df[spread_df['generateTs'] > now_time - timedelta(hours=spread_df_update_period)]
        # 插入
        spread_df = pd.concat([spread_df, temp_df], axis=0)
        spread_df.index.name = 'pair_instrument_key'
    return spread_df


def create_last_spread_df(last_spread_dict):
    last_spread_df = pd.DataFrame(last_spread_dict).transpose()
    last_spread_df['generateTs'] = last_spread_df['gts'].apply(lambda x: datetime.fromtimestamp(x / 1000000))
    last_spread_df.index.name = 'pair_instrument_key'
    return last_spread_df