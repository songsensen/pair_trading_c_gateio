import sys
sys.path.append('..')
from utility.algo_data_struct import *
import math
import sys
import os
import copy
from datetime import datetime


class AlgoOrderManager:
    # custom_index是需要建立索引的字段列表
    def __init__(self, strategy_name):
        # 默认索引
        self.strategy_order_id = {}
        # self.order_status = dict()
        self.instrument_key = {}
        self.sys_delay = 0
        self.strategy_name = strategy_name

    def insert_order_by_order(self, algo_order):
        self.strategy_order_id[algo_order.strategyOrderId] = algo_order
        if algo_order.pairInstrumentKey not in self.instrument_key:
            self.instrument_key[algo_order.pairInstrumentKey] = {}
        self.instrument_key[algo_order.pairInstrumentKey][algo_order.strategyOrderId] = algo_order

    def delete_order_by_order(self, algo_order):
        if algo_order.strategyOrderId in self.strategy_order_id:
            self.strategy_order_id.pop(algo_order.strategyOrderId, None)
        if algo_order.pairInstrumentKey in self.instrument_key:
            if algo_order.strategyOrderId in self.instrument_key[algo_order.pairInstrumentKey]:
                self.instrument_key[algo_order.pairInstrumentKey].pop(algo_order.strategyOrderId, None)
                if len(self.instrument_key[algo_order.pairInstrumentKey]) == 0:
                    self.instrument_key.pop(algo_order.pairInstrumentKey, None)

    # 按照id查询订单
    def select_order_by_strategy_order_id(self, strategyOrderId):
        if strategyOrderId in self.strategy_order_id:
            return self.strategy_order_id[strategyOrderId]
        else:
            return None

    # on_order 更新订单
    def update_order_at_cancel(self, algo_order):
        algo_order.updateTime = datetime.utcnow().strftime("%b %d %Y %H:%M:%S.%f")
        algo_order.orderStatus = CommandType.CommandType_CANCEL
        algo_order.orderStatusSeries.insert(0, (algo_order.updateTime, algo_order.orderStatus))

    # on_order 更新订单
    def update_order_at_query(self, algo_order):
        algo_order.updateTime = datetime.utcnow().strftime("%b %d %Y %H:%M:%S.%f")
        algo_order.orderStatus = CommandType.CommandType_QUERY
        algo_order.orderStatusSeries.insert(0, (algo_order.updateTime, algo_order.orderStatus))

    # on_order 更新订单
    def update_order_at_modify(self, algo_order, modify_dict):
        algo_order.updateTime = datetime.utcnow().strftime("%b %d %Y %H:%M:%S.%f")
        algo_order.orderStatus = CommandType.CommandType_MODIFY
        algo_order.orderStatusSeries.insert(0, (algo_order.updateTime, algo_order.orderStatus))
        # 这里有问题 没有修正订单
        for key, value in modify_dict.items():
            # algo_order.key = value
            setattr(algo_order, key, value)

    # on_order 更新订单
    def update_order_on_aec(self, aec_msg):
        if aec_msg['sccId'] == self.strategy_name:
            algo_order = self.select_order_by_strategy_order_id(aec_msg['clientOrderId'])
            if algo_order is not None:
                algo_order.updateTime = datetime.utcnow().strftime("%b %d %Y %H:%M:%S.%f")
                if CommandType(aec_msg['commandType']) == CommandType.CommandType_PendingNew and algo_order.orderStatus == CommandType.CommandType_New:
                    algo_order.orderStatus = CommandType(aec_msg['commandType'])
                if CommandType(aec_msg['commandType']) == CommandType.CommandType_QUERYING and algo_order.orderStatus == CommandType.CommandType_QUERY:
                    algo_order.orderStatus = CommandType(aec_msg['commandType'])
                if CommandType(aec_msg['commandType']) == CommandType.CommandType_CANCELLING and algo_order.orderStatus == CommandType.CommandType_CANCEL:
                    algo_order.orderStatus = CommandType(aec_msg['commandType'])
                if CommandType(aec_msg['commandType']) == CommandType.CommandType_MODIFYING and algo_order.orderStatus == CommandType.CommandType_MODIFY:
                    algo_order.orderStatus = CommandType(aec_msg['commandType'])
                algo_order.orderStatusSeries.insert(0, (algo_order.updateTime, algo_order.orderStatus))
                return algo_order

    # on_order 更新订单
    def update_order_on_utrade(self, utrade_msg):
        if utrade_msg['sccId'] == self.strategy_name:
            algo_order = self.select_order_by_strategy_order_id(utrade_msg['clientOrderId'])
            if algo_order is not None:
                algo_order.updateTime = datetime.utcnow().strftime("%b %d %Y %H:%M:%S.%f")
                algo_order.orderStatus = CommandType(utrade_msg['commandType'])
                algo_order.orderStatusSeries.insert(0, (algo_order.updateTime, algo_order.orderStatus))
                algo_order.systemOrderId = utrade_msg['jsonBody']['algoOrderId']
                if algo_order.orderStatus in [CommandType.CommandType_QUERIED,
                                              CommandType.CommandType_UPDATE,
                                              CommandType.CommandType_CANCELED,
                                              CommandType.CommandType_ERROR,
                                              CommandType.CommandType_FINISHED,
                                              ]:
                    algo_order.pairActiveTotalPrice = float(utrade_msg['jsonBody']['pairActiveTotalPrice'])
                    algo_order.pairTotalVolume = float(utrade_msg['jsonBody']['pairTotalVolume'])
                    algo_order.pairPassiveTotalPrice = float(utrade_msg['jsonBody']['pairPassiveTotalPrice'])
                return algo_order
        return None

    # on_order 更新找不到的订单, 这时候不对成交持仓信息进行更新
    def update_not_find_order_on_utrade(self, utrade_msg):
        if utrade_msg['sccId'] == self.strategy_name:
            algo_order = self.select_order_by_strategy_order_id(utrade_msg['clientOrderId'])
            if algo_order is not None:
                algo_order.updateTime = datetime.utcnow().strftime("%b %d %Y %H:%M:%S.%f")
                algo_order.orderStatus = CommandType(utrade_msg['commandType'])
                algo_order.orderStatusSeries.insert(0, (algo_order.updateTime, algo_order.orderStatus))
                return algo_order
        return None


    def create_algo_pair_order(self, ctx, pair_info):
        pair_instrument_key = f"{pair_info['active_instrument_key']}|{pair_info['passive_instrument_key']}"
        # 偏离过大只做回归不做扩大
        algo_order = AlgoPairOrder(
            algoStrategyName=ctx.strategy_name,
            strategyOrderId=ctx.strategy_name + '_' + str(int(datetime.utcnow().timestamp())) + '_' + str(ctx.algo_order_id),
            pairInstrumentKey=pair_instrument_key,
            baseAsset=ctx.base_asset,
            activePriceTakerPct=ctx.activePriceTakerPct,
            activePriceMakerPct=ctx.activePriceMakerPct,
            activeAccountId=ctx.activeAccountId,
            activeDriveType=ctx.activeDriveType,
            passivePriceTakerPct=ctx.passivePriceTakerPct,
            passivePriceMakerPct=ctx.passivePriceMakerPct,
            passiveAccountId=ctx.passiveAccountId,
            passiveDriveType=ctx.passiveDriveType,
            passiveVolumePct=ctx.passiveVolumePct,
            ttTargetVolume=pair_info['ttTargetVolume'],  # 手数
            mtTargetVolume=pair_info['mtTargetVolume'],  # 手数
            minVolume=pair_info['minVolume'],
            # fishingSlippagePct=0.8,
            ttOLStartSpread=pair_info['ttOLStartSpread'],
            ttOLEndSpread=pair_info['ttOLEndSpread'],
            ttOLStartVolume=pair_info['ttOLStartVolume'],
            ttOLEndVolume=pair_info['ttOLEndVolume'],
            ttCLStartSpread=pair_info['ttCLStartSpread'],
            ttCLEndSpread=pair_info['ttCLEndSpread'],
            ttCLStartVolume=pair_info['ttCLStartVolume'],
            ttCLEndVolume=pair_info['ttCLEndVolume'],
            ttOSStartSpread=pair_info['ttOSStartSpread'],
            ttOSEndSpread=pair_info['ttOSEndSpread'],
            ttOSStartVolume=pair_info['ttOSStartVolume'],
            ttOSEndVolume=pair_info['ttOSEndVolume'],
            ttCSStartSpread=pair_info['ttCSStartSpread'],
            ttCSEndSpread=pair_info['ttCSEndSpread'],
            ttCSStartVolume=pair_info['ttCSStartVolume'],
            ttCSEndVolume=pair_info['ttCSEndVolume'],
            mtOLStartSpread=pair_info['mtOLStartSpread'],
            mtOLEndSpread=pair_info['mtOLEndSpread'],
            mtOLStartVolume=pair_info['mtOLStartVolume'],
            mtOLEndVolume=pair_info['mtOLEndVolume'],
            mtCLStartSpread=pair_info['mtCLStartSpread'],
            mtCLEndSpread=pair_info['mtCLEndSpread'],
            mtCLStartVolume=pair_info['mtCLStartVolume'],
            mtCLEndVolume=pair_info['mtCLEndVolume'],
            mtOSStartSpread=pair_info['mtOSStartSpread'],
            mtOSEndSpread=pair_info['mtOSEndSpread'],
            mtOSStartVolume=pair_info['mtOSStartVolume'],
            mtOSEndVolume=pair_info['mtOSEndVolume'],
            mtCSStartSpread=pair_info['mtCSStartSpread'],
            mtCSEndSpread=pair_info['mtCSEndSpread'],
            mtCSStartVolume=pair_info['mtCSStartVolume'],
            mtCSEndVolume=pair_info['mtCSEndVolume'],
            ttOLSwitch=bool(pair_info['ttOLSwitch']),
            ttCLSwitch=bool(pair_info['ttCLSwitch']),
            ttOSSwitch=bool(pair_info['ttOSSwitch']),
            ttCSSwitch=bool(pair_info['ttCSSwitch']),
            mtOLSwitch=bool(pair_info['mtOLSwitch']),
            mtCLSwitch=bool(pair_info['mtCLSwitch']),
            mtOSSwitch=bool(pair_info['mtOSSwitch']),
            mtCSSwitch=bool(pair_info['mtCSSwitch']),
            profitSwitch=ctx.profitSwitch,
            profitPct=pair_info['profitPct'],
            activePriceTickFlag=ctx.activePriceTickFlag,
            activePriceTickNum=ctx.activePriceTickNum,
            passivePriceTickFlag=ctx.passivePriceTickFlag,
            passivePriceTickNum=ctx.passivePriceTickNum,
            activeMakerFeeRate=ctx.activeMakerFeeRate,
            activeTakerFeeRate=ctx.activeTakerFeeRate,
            passiveMakerFeeRate=ctx.passiveMakerFeeRate,
            passiveTakerFeeRate=ctx.passiveTakerFeeRate,
            activeTakerSlippage=float(pair_info['activeTakerSlippage']),
            activeMakerSlippage=float(pair_info['activeMakerSlippage']),
            passiveTakerSlippage=float(pair_info['passiveTakerSlippage']),
            passiveMakerSlippage=float(pair_info['passiveMakerSlippage']),
            maxMTOrderSize=ctx.maxMTOrderSize,
            maxTTOrderSize=ctx.maxTTOrderSize,
            pairActiveTotalPrice=pair_info['pairActiveTotalPrice'],
            pairTotalVolume=pair_info['pairTotalVolume'],
            pairPassiveTotalPrice=pair_info['pairPassiveTotalPrice'],
            activeMakerCancelOrderTime=ctx.activeMakerCancelOrderTime,
            activeTakerCancelOrderTime=ctx.activeTakerCancelOrderTime,
            passiveMakerCancelOrderTime=ctx.passiveMakerCancelOrderTime,
            passiveTakerCancelOrderTime=ctx.passiveTakerCancelOrderTime,
            activePassiveCancelOrderPct=ctx.activePassiveCancelOrderPct,
            activeMakerCancelOrderPct=ctx.activeMakerCancelOrderPct,
            activeTakerCancelOrderPct=ctx.activeTakerCancelOrderPct,
            passiveMakerCancelOrderPct=ctx.passiveMakerCancelOrderPct,
            passiveTakerCancelOrderPct=ctx.passiveTakerCancelOrderPct,
            activeOrderType=ctx.activeOrderType,
            passiveOrderType=ctx.passiveOrderType,
            targetSpreadType=ctx.targetSpreadType
        )
        ctx.algo_order_id += 1
        return algo_order

    def create_modify_dict(self, ctx, pair_info):
        modify_dict = {}
        modify_dict['profitSwitch'] = bool(pair_info['profitSwitch'])
        modify_dict['profitPct'] = pair_info['profitPct']
        modify_dict['ttOLSwitch'] = bool(pair_info['ttOLSwitch'])
        modify_dict['ttOSSwitch'] = bool(pair_info['ttOSSwitch'])
        modify_dict['mtOLSwitch'] = bool(pair_info['mtOLSwitch'])
        modify_dict['mtOSSwitch'] = bool(pair_info['mtOSSwitch'])

        modify_dict['ttOLStartSpread'] = pair_info['ttOLStartSpread']
        modify_dict['ttOLEndSpread'] = pair_info['ttOLEndSpread']
        modify_dict['ttOLStartVolume'] = pair_info['ttOLStartVolume']
        modify_dict['ttOLEndVolume'] = pair_info['ttOLEndVolume']
        modify_dict['ttCLStartSpread'] = pair_info['ttCLStartSpread']
        modify_dict['ttCLEndSpread'] = pair_info['ttCLEndSpread']
        modify_dict['ttCLStartVolume'] = pair_info['ttCLStartVolume']
        modify_dict['ttCLEndVolume'] = pair_info['ttCLEndVolume']
        modify_dict['ttOSStartSpread'] = pair_info['ttOSStartSpread']
        modify_dict['ttOSEndSpread'] = pair_info['ttOSEndSpread']
        modify_dict['ttOSStartVolume'] = pair_info['ttOSStartVolume']
        modify_dict['ttOSEndVolume'] = pair_info['ttOSEndVolume']
        modify_dict['ttCSStartSpread'] = pair_info['ttCSStartSpread']
        modify_dict['ttCSEndSpread'] = pair_info['ttCSEndSpread']
        modify_dict['ttCSStartVolume'] = pair_info['ttCSStartVolume']
        modify_dict['ttCSEndVolume'] = pair_info['ttCSEndVolume']
        modify_dict['mtOLStartSpread'] = pair_info['mtOLStartSpread']
        modify_dict['mtOLEndSpread'] = pair_info['mtOLEndSpread']
        modify_dict['mtOLStartVolume'] = pair_info['mtOLStartVolume']
        modify_dict['mtOLEndVolume'] = pair_info['mtOLEndVolume']
        modify_dict['mtCLStartSpread'] = pair_info['mtCLStartSpread']
        modify_dict['mtCLEndSpread'] = pair_info['mtCLEndSpread']
        modify_dict['mtCLStartVolume'] = pair_info['mtCLStartVolume']
        modify_dict['mtCLEndVolume'] = pair_info['mtCLEndVolume']
        modify_dict['mtOSStartSpread'] = pair_info['mtOSStartSpread']
        modify_dict['mtOSEndSpread'] = pair_info['mtOSEndSpread']
        modify_dict['mtOSStartVolume'] = pair_info['mtOSStartVolume']
        modify_dict['mtOSEndVolume'] = pair_info['mtOSEndVolume']
        modify_dict['mtCSStartSpread'] = pair_info['mtCSStartSpread']
        modify_dict['mtCSEndSpread'] = pair_info['mtCSEndSpread']
        modify_dict['mtCSStartVolume'] = pair_info['mtCSStartVolume']
        modify_dict['mtCSEndVolume'] = pair_info['mtCSEndVolume']
        return modify_dict

    def create_close_modify_dict(self, pair_info, modify_shift_pct: float=0.0002):
        modify_dict = {}
        modify_dict['profitSwitch'] = False
        modify_dict['profitPct'] = 0
        modify_dict['ttOLSwitch'] = False
        modify_dict['ttOSSwitch'] = False
        modify_dict['ttCLSwitch'] = False
        modify_dict['ttCSSwitch'] = False
        modify_dict['mtOLSwitch'] = False
        modify_dict['mtOSSwitch'] = False
        modify_dict['mtCLSwitch'] = True
        modify_dict['mtCSSwitch'] = True
        modify_dict['ttOLStartSpread'] = pair_info['ttOLStartSpread']
        modify_dict['ttOLEndSpread'] = pair_info['ttOLEndSpread']
        modify_dict['ttOLStartVolume'] = pair_info['ttOLStartVolume']
        modify_dict['ttOLEndVolume'] = pair_info['ttOLEndVolume']
        modify_dict['ttCLStartSpread'] = pair_info['ttCLStartSpread'] - modify_shift_pct
        modify_dict['ttCLEndSpread'] = pair_info['ttCLEndSpread'] - modify_shift_pct
        modify_dict['ttCLStartVolume'] = pair_info['ttCLStartVolume']
        modify_dict['ttCLEndVolume'] = pair_info['ttCLEndVolume']
        modify_dict['ttOSStartSpread'] = pair_info['ttOSStartSpread']
        modify_dict['ttOSEndSpread'] = pair_info['ttOSEndSpread']
        modify_dict['ttOSStartVolume'] = pair_info['ttOSStartVolume']
        modify_dict['ttOSEndVolume'] = pair_info['ttOSEndVolume']
        modify_dict['ttCSStartSpread'] = pair_info['ttCSStartSpread'] + modify_shift_pct
        modify_dict['ttCSEndSpread'] = pair_info['ttCSEndSpread'] + modify_shift_pct
        modify_dict['ttCSStartVolume'] = pair_info['ttCSStartVolume']
        modify_dict['ttCSEndVolume'] = pair_info['ttCSEndVolume']
        modify_dict['mtOLStartSpread'] = pair_info['mtOLStartSpread']
        modify_dict['mtOLEndSpread'] = pair_info['mtOLEndSpread']
        modify_dict['mtOLStartVolume'] = pair_info['mtOLStartVolume']
        modify_dict['mtOLEndVolume'] = pair_info['mtOLEndVolume']
        modify_dict['mtCLStartSpread'] = pair_info['mtCLStartSpread'] - modify_shift_pct
        modify_dict['mtCLEndSpread'] = pair_info['mtCLEndSpread'] - modify_shift_pct
        modify_dict['mtCLStartVolume'] = pair_info['mtCLStartVolume']
        modify_dict['mtCLEndVolume'] = pair_info['mtCLEndVolume']
        modify_dict['mtOSStartSpread'] = pair_info['mtOSStartSpread']
        modify_dict['mtOSEndSpread'] = pair_info['mtOSEndSpread']
        modify_dict['mtOSStartVolume'] = pair_info['mtOSStartVolume']
        modify_dict['mtOSEndVolume'] = pair_info['mtOSEndVolume']
        modify_dict['mtCSStartSpread'] = pair_info['mtCSStartSpread'] + modify_shift_pct
        modify_dict['mtCSEndSpread'] = pair_info['mtCSEndSpread'] + modify_shift_pct
        modify_dict['mtCSStartVolume'] = pair_info['mtCSStartVolume']
        modify_dict['mtCSEndVolume'] = pair_info['mtCSEndVolume']
        return modify_dict


    def save_algo_order(self, ctx, algo_order):
        if algo_order is not None:
            if algo_order.pairInstrumentKey in ctx.last_spread:
                last_spread = ctx.last_spread[algo_order.pairInstrumentKey]
                custominfo = {'spreadBidAsk': last_spread['sba'], 'spreadBidBid': last_spread['sbb'], 'spreadAskBid': last_spread['sab'], 'spreadAskAsk': last_spread['saa'], 'spreadBidAskTema': last_spread['sbat'], 'spreadBidBidTema': last_spread['sbbt'], 'spreadAskBidTema': last_spread['sabt'], 'spreadAskAskTema': last_spread['saat'], 'activeFundingRate': last_spread['afr'], 'passiveFundingRate': last_spread['pfr']}
            else:
                custominfo = {'spreadBidAsk': '', 'spreadBidBid': '', 'spreadAskBid': '', 'spreadAskAsk': '', 'spreadBidAskTema': '', 'spreadBidBidTema': '', 'spreadAskBidTema': '', 'spreadAskAskTema': '', 'activeFundingRate': '', 'passiveFundingRate': ''}
            ctx.logging.save_info(algo_order, ctx.oflist, custominfo, ctx.cflist)