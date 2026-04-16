import sys, os
from datetime import datetime, timedelta
sys.path.append('..')
from utility.account_manager import *
from utility.algo_order_manager import *

def report_error_flag(lark_obj, logger_obj, strategy_name):
    exc_type, exc_obj, exc_tb = sys.exc_info()
    fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
    print(exc_type, fname, exc_tb.tb_lineno)
    logger_obj.save_info('log_error', f'{exc_type}{fname}{exc_tb.tb_lineno}')
    error_msg = f'{exc_type}{fname}{exc_tb.tb_lineno}'
    text = "<at user_id='all'>所有人</at>\n"
    text = text + f"【Error】:{datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')}\n"
    text = text + f"{strategy_name}:\n"
    text = text + f"error_flag = True\n"
    text = text + f"error_msg = {error_msg}\n"
    lark_obj.post_lark_pure(text)


def report_algo_order(command_str, algo_order, strategy_name, lark_obj, logger_obj):
    text = f"【Info】:{datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')}\n"
    text = text + f"{strategy_name}:\n"
    text = text + f"{command_str}:\n"
    text = text + f"strategyOrderId:  {algo_order.strategyOrderId}\n"
    text = text + f"pairInstrumentKey:  {algo_order.pairInstrumentKey}\n"
    text = text + f"pairTotalVolume:  {algo_order.pairTotalVolume}\n"
    text = text + f"pairActiveTotalPrice:  {algo_order.pairActiveTotalPrice}\n"
    text = text + f"pairPassiveTotalPrice:  {algo_order.pairPassiveTotalPrice}\n"
    text = text + f"ttOLSwitch:  {algo_order.ttOLSwitch}\n"
    text = text + f"ttOSSwitch:  {algo_order.ttOSSwitch}\n"
    text = text + f"mtOLSwitch:  {algo_order.mtOLSwitch}\n"
    text = text + f"mtOSSwitch:  {algo_order.mtOSSwitch}\n"
    text = text + f"mtOLStartSpread:  {algo_order.mtOLStartSpread}\n"
    text = text + f"mtOSStartSpread:  {algo_order.mtOSStartSpread}\n"
    text = text + f"mtCLStartSpread:  {algo_order.mtCLStartSpread}\n"
    text = text + f"mtCSStartSpread:  {algo_order.mtCSStartSpread}\n"
    text = text + f"ttOLStartSpread:  {algo_order.ttOLStartSpread}\n"
    text = text + f"ttOSStartSpread:  {algo_order.ttOSStartSpread}\n"
    text = text + f"ttCLStartSpread:  {algo_order.ttCLStartSpread}\n"
    text = text + f"ttCSStartSpread:  {algo_order.ttCSStartSpread}\n"
    lark_obj.post_lark_pure(text)
    logger_obj.save_info('log_info', text)


def report_error_algo_order(algo_order, msg, strategy_name, lark_obj, logger_obj):
    text = "<at user_id='all'>所有人</at>\n"
    text = text + f"【Error】:{datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')}\n"
    text = text + f"{strategy_name}:\n"
    text = text + f"Error AlgoOrder!!! Check position!!! \n"
    text = text + f"strategyOrderId:  {algo_order.strategyOrderId}\n"
    text = text + f"pairInstrumentKey:  {algo_order.pairInstrumentKey}\n"
    text = text + f"pairTotalVolume:  {algo_order.pairTotalVolume}\n"
    text = text + f"pairActiveTotalPrice:  {algo_order.pairActiveTotalPrice}\n"
    text = text + f"pairPassiveTotalPrice:  {algo_order.pairPassiveTotalPrice}\n"
    text = text + f"error_msg:  {msg}\n"
    lark_obj.post_lark_pure(text)
    logger_obj.save_info('log_error', text)


def report_exposure_algo_order(algo_order, temp_pair_info, strategy_name, lark_obj, logger_obj):
    text = "<at user_id='all'>所有人</at>\n"
    text = text + f"【Error】:{datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')}\n"
    text = text + f"{strategy_name}:\n"
    text = text + "cancel_exposure_algo_order:\n"
    text = text + f"strategyOrderId:  {algo_order.strategyOrderId}\n"
    text = text + f"pairInstrumentKey:  {algo_order.pairInstrumentKey}\n"
    text = text + f"pairTotalVolume:  {algo_order.pairTotalVolume}\n"
    text = text + f"pairActiveTotalPrice:  {algo_order.pairActiveTotalPrice}\n"
    text = text + f"pairPassiveTotalPrice:  {algo_order.pairPassiveTotalPrice}\n"
    text = text + f"activeRealPosition:  {temp_pair_info['activeRealPosition']}\n"
    text = text + f"passiveRealPosition:  {temp_pair_info['passiveRealPosition']}\n"
    lark_obj.post_lark_pure(text)
    logger_obj.save_info('log_error', text)


def report_algo_order_count_error(algo_order, algo_od_mgr, strategy_name, lark_obj, logger_obj):
    text = "<at user_id='all'>所有人</at>\n"
    text = text + f"【Error】:{datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')}\n"
    text = text + f"{strategy_name}:\n"
    text = text + "check same instrument order > max_same_instrument_orders:\n"
    text = text + f"strategyOrderId:  {algo_order.strategyOrderId}\n"
    text = text + f"pairInstrumentKey:  {algo_order.pairInstrumentKey}\n"
    text = text + f"same instrument order: {len(algo_od_mgr.instrument_key[algo_order.pairInstrumentKey])}\n"
    lark_obj.post_lark_pure(text)
    logger_obj.save_info('log_error', text)


def report_kline_error(strategy_name, lark_obj, logger_obj):
    text = "<at user_id='all'>所有人</at>\n"
    text = text + f"【Error】:{datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')}\n"
    text = text + f"{strategy_name}:\n"
    text = text + "update Kline error, check dolphin\n"
    lark_obj.post_lark_pure(text)
    logger_obj.save_info('log_error', text)


def report_funding_risk(strategy_name, pair_info, lark_obj):
    text = f"【FundingInfo】:{datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')}\n"
    text = text + f"{strategy_name}:\n"
    total_funding_profit = 0
    for i in range(len(pair_info.index)):
        temp_pair_info = pair_info.iloc[i]
        temp_position_value = temp_pair_info['positionValue']
        funding_risk = 0
        if temp_pair_info['positionValue'] > 50:
            funding_risk = temp_pair_info['positionValue'] * (temp_pair_info.loc['passiveFundingRate'] - temp_pair_info.loc['activeFundingRate'])
        elif temp_pair_info['positionValue'] < -50:
            funding_risk = -temp_pair_info['positionValue'] * (temp_pair_info.loc['activeFundingRate'] - temp_pair_info.loc['passiveFundingRate'])
        total_funding_profit += funding_risk
        if funding_risk < -30:
            text = text + f"{temp_pair_info.loc['active_instrument_key'].split('.')[2].split('-')[0]} pv:{round(temp_position_value, 2)} fundingrisk: {round(funding_risk,2)} \n"
    text = text + f"total_funding_profit: {round(total_funding_profit, 2)}"
    lark_obj.post_lark_pure(text)

def report_stats(active_total_pnl, passive_total_pnl, drawdown, just_close_flag, ac_mgr, algo_od_mgr, pair_info, strategy_name, lark_obj, logger_obj):
    total_pnl, float_pnl = ac_mgr.calculate_usdt_swap_pnl()
    spread_qualified_index = (datetime.utcnow().timestamp() * 1000000 - pair_info['lastGenerateTS']) < 30 * 1000000
    spread_qualified_count = spread_qualified_index.sum()
    pair_count = len(pair_info.index)
    position_value_net = pair_info['positionValue'].sum()
    position_value_all = pair_info['positionValue'].abs().sum()
    pair_info['activeRealPosition'] = pair_info['activeRealPosition'].fillna(0)
    pair_info['passiveRealPosition'] = pair_info['passiveRealPosition'].fillna(0)
    exposure = (pair_info.loc[:, 'activeRealPosition'] * pair_info.loc[:, 'active_multiple'] + pair_info.loc[:, 'passiveRealPosition'] * pair_info.loc[:, 'passive_multiple']) * pair_info.loc[:, 'activePriceTema']
    # pair_value_diff = (pair_info.loc[:, 'pairTotalVolume'] - pair_info.loc[:, 'activeRealPosition']) * pair_info.loc[:, 'activePriceTema']*  pair_info.loc[:, 'active_multiple']
    # max_diff = pair_value_diff.abs().max()
    max_exposure = exposure.abs().max()
    at_all_flag = False
    text_at_all = "<at user_id='all'>所有人</at>\n"
    if spread_qualified_count < pair_count * 0.5:
        at_all_flag = True
        text_at_all = text_at_all + "【Data Error】:have to check dbp data \n"
    if max_exposure > 50:
        at_all_flag = True
        text_at_all = text_at_all + "【Exposure Error】:have to check exposure \n"
    # if max_diff > 500:
    #     at_all_flag = True
    #     text_at_all = text_at_all + "【Position Error】:have to check position diff \n"
    text_sum = f'total_pnl: {round(total_pnl,2)} float_pnl: {round(float_pnl,2)} drawdown:{round(drawdown,4)} just_close_flag:{just_close_flag}\n'
    text_sum = text_sum + f'active_total_pnl: {round(active_total_pnl, 2)} passive_total_pnl: {round(passive_total_pnl, 2)} \n'
    text_sum = text_sum + f'Spread Qualified: ({spread_qualified_count}/{pair_count})={round(spread_qualified_count / pair_count * 100, 0)}%\n'
    text_sum = text_sum + f'pvAll:{round(position_value_all, 2)}  pvNet: {round(position_value_net, 2)}  max_exposure: {round(max_exposure, 2)} \n'
    # text_sum = text_sum + f'pvAll:{round(position_value_all,2)}  pvNet: {round(position_value_net, 2)}  max_exposure: {round(max_exposure,2)} max_diff: {round(max_diff,2)}\n'
    text = ""
    if at_all_flag:
        text = text + text_at_all
    text = text + f"【Stats】:{datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')}\n"
    text = text + f"{strategy_name}:\n"
    text = text + text_sum
    text = text + f"Algo_orders:\n"
    for strategy_order_id, algo_order in algo_od_mgr.strategy_order_id.items():
        if abs(algo_order.pairTotalVolume) > 0.000001:
            lc_pct = algo_order.pairPassiveTotalPrice / algo_order.pairActiveTotalPrice - 1
        else:
            lc_pct = 0
        text = text + f"ik:{algo_order.activeInstrumentKey.split('.')[2].split('-')[0]}  st: {algo_order.orderStatus}  pvol:{round(algo_order.pairTotalVolume,5)}  lp:{round(lc_pct, 4)}  tag:{algo_order.operate_tag}"
        text = text + '\n'
    text1 = ''
    text2 = ''
    for i in range(len(pair_info.index)):
        temp_pair_info = pair_info.iloc[i]
        open_long_funding_profit = temp_pair_info.loc['activeFundingRate'] - temp_pair_info.loc['passiveFundingRate']
        open_short_funding_profit = temp_pair_info.loc['passiveFundingRate'] - temp_pair_info.loc['activeFundingRate']
        if abs(temp_pair_info['positionValue']) > 10 or abs(temp_pair_info['activeRealPosition']) > 0 or abs(temp_pair_info['passiveRealPosition']) > 0:
            text1 = text1 + f"ik: {temp_pair_info.loc['active_instrument_key'].split('.')[2].split('-')[0]} "
            text1 = text1 + f"olq: {round(temp_pair_info.loc['mt_except_open_long_spread_q'], 5)} "
            text1 = text1 + f"osq: {round(temp_pair_info.loc['mt_except_open_short_spread_q'], 5)} "
            text1 = text1 + f"oln: {round(temp_pair_info.loc['mt_except_open_long_spread_n'], 5)} "
            text1 = text1 + f"osn: {round(temp_pair_info.loc['mt_except_open_short_spread_n'], 5)} "
            text1 = text1 + f"epft: {round(temp_pair_info.loc['except_profit'], 5)} "
            text1 = text1 + f"pvol: {round(temp_pair_info.loc['pairTotalVolume'], 5)} "
            text1 = text1 + f"pv: {round(temp_pair_info.loc['positionValue'], 5)} "
            text1 = text1 + f"apos: {round(temp_pair_info.loc['activeRealPosition'], 5)} "
            text1 = text1 + f"ppos: {round(temp_pair_info.loc['passiveRealPosition'], 5)} "
            text1 = text1 + f"expo: {round(exposure[i],2)} "
            # text1 = text1 + f"pvdf: {round(pair_value_diff[i], 2)} "
            text1 = text1 + f"lp: {round(temp_pair_info.loc['pairPassiveTotalPrice'] / temp_pair_info.loc['pairActiveTotalPrice'] - 1, 5)} "
            if temp_pair_info['positionValue'] >= 0:
                text1 = text1 + f"fp: {round(open_short_funding_profit, 5)} "
            else:
                text1 = text1 + f"fp: {round(open_long_funding_profit, 5)} "
            text1 = text1 + '\n'
        elif temp_pair_info.loc['except_profit'] > 0.0002 and temp_pair_info.loc['except_amount_flag'] == True:
            text2 = text2 + f"ik: {temp_pair_info.loc['active_instrument_key'].split('.')[2].split('-')[0]} "
            text2 = text2 + f"olq: {round(temp_pair_info.loc['mt_except_open_long_spread_q'], 5)} "
            text2 = text2 + f"osq: {round(temp_pair_info.loc['mt_except_open_short_spread_q'], 5)} "
            text2 = text2 + f"oln: {round(temp_pair_info.loc['mt_except_open_long_spread_n'], 5)} "
            text2 = text2 + f"osn: {round(temp_pair_info.loc['mt_except_open_short_spread_n'], 5)} "
            text2 = text2 + f"epft: {round(temp_pair_info.loc['except_profit'], 5)} "

            text2 = text2 + '\n'

    text = text + f"Pair_infos:\n" + text1 + text2
    lark_obj.post_lark_pure(text)
    logger_obj.save_info('log_info', text)