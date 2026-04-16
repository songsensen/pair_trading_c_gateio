from datetime import datetime
from utility.algo_data_struct import *
from utility.algo_order_manager import *
from utility.quant_utility import *


def create_algo_order(aec, aec_pb_channel, strategy_name, aec_name, algo_order_mgr, algo_order):
    jsonBody = object_to_dict(algo_order)
    jsonBody.pop('updateTime', None)
    jsonBody.pop('orderStatus', None)
    jsonBody.pop('orderStatusSeries', None)
    jsonBody['DB_mdChannels'] = [algo_order.pairInstrumentKey]
    order_dict = {'sccId': strategy_name,
                  'toAec': aec_name,
                  'clientOrderId': algo_order.strategyOrderId,
                  'commandType': CommandType.CommandType_New,
                  'insertTime': datetime.utcnow().timestamp(),
                  'jsonBody': jsonBody}
    aec.sendcommand(aec_pb_channel, order_dict)
    algo_order_mgr.insert_order_by_order(algo_order)


def query_algo_order(aec, aec_pb_channel, strategy_name, aec_name, algo_order_mgr, algo_order):
    jsonBody = {'systemOrderId': algo_order.systemOrderId}
    jsonBody.pop('updateTime', None)
    jsonBody.pop('orderStatus', None)
    jsonBody.pop('orderStatusSeries', None)
    jsonBody['DB_mdChannels'] = [algo_order.pairInstrumentKey]
    order_dict = {'sccId': strategy_name,
                  'toAec': aec_name,
                  'clientOrderId': algo_order.strategyOrderId,
                  'commandType': CommandType.CommandType_QUERY,
                  'insertTime': datetime.utcnow().timestamp(),
                  'jsonBody': jsonBody}
    aec.sendcommand(aec_pb_channel, order_dict)
    algo_order_mgr.update_order_at_query(algo_order)


def cancel_algo_order(aec, aec_pb_channel, strategy_name, aec_name, algo_order_mgr, algo_order):
    jsonBody = {'systemOrderId': algo_order.systemOrderId}
    jsonBody.pop('updateTime', None)
    jsonBody.pop('orderStatus', None)
    jsonBody.pop('orderStatusSeries', None)
    jsonBody['DB_mdChannels'] = [algo_order.pairInstrumentKey]
    order_dict = {'sccId': strategy_name,
                  'toAec': aec_name,
                  'clientOrderId': algo_order.strategyOrderId,
                  'commandType': CommandType.CommandType_CANCEL,
                  'insertTime': datetime.utcnow().timestamp(),
                  'jsonBody': jsonBody}
    aec.sendcommand(aec_pb_channel, order_dict)
    algo_order_mgr.update_order_at_cancel(algo_order)


def modify_algo_order(aec, aec_pb_channel, strategy_name, aec_name, algo_order_mgr, algo_order, modify_dict):
    jsonBody = {'systemOrderId': algo_order.systemOrderId}
    jsonBody.pop('updateTime', None)
    jsonBody.pop('orderStatus', None)
    jsonBody.pop('orderStatusSeries', None)
    jsonBody['DB_mdChannels'] = [algo_order.pairInstrumentKey]
    for key, value in modify_dict.items():
        jsonBody[key] = value
    order_dict = {'sccId': strategy_name,
                  'toAec': aec_name,
                  'clientOrderId': algo_order.strategyOrderId,
                  'commandType': CommandType.CommandType_MODIFY,
                  'insertTime': datetime.utcnow().timestamp(),
                  'jsonBody': jsonBody}
    aec.sendcommand(aec_pb_channel, order_dict)
    algo_order_mgr.update_order_at_modify(algo_order, modify_dict)

