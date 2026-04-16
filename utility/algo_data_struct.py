from enum import IntEnum
from datetime import datetime


class AlgoType(IntEnum):
    AlgoType_Basic = 1
    AlgoType_PairTrading = 2
    AlgoType_FishingTrading = 3


class ActiveVolumeCalcualteType(IntEnum):
    ActiveVolumeCalcualteType_PassiveVolumePct = 1


class DriveType(IntEnum):
    DriveType_ACTIVE = 1
    DriveType_PASSIVE = 2
    DriveType_BOTH = 3


class OrderType(IntEnum):
    OrderType_LIMIT = 1
    OrderType_MARKET = 2
    OrderType_POST_ONLY = 3
    OrderType_FOK = 4
    OrderType_IOC = 5
    OrderType_UNKNOWN = 6


class TargetSpreadPrice(IntEnum):
    TargetSpreadPrice_NOW = 1
    TargetSpreadPrice_NOW_MEAN = 2


class CommandType(IntEnum):
    CommandType_New = 1
    CommandType_PendingNew = 2
    CommandType_TRADING = 3
    CommandType_CANCEL = 4
    CommandType_CANCELLING = 5
    CommandType_UCANCELLING = 6
    CommandType_CANCELED = 7
    CommandType_MODIFY = 8
    CommandType_MODIFYING = 9
    CommandType_MODIFIED = 10
    CommandType_QUERY = 11
    CommandType_QUERYING = 12
    CommandType_QUERIED = 13
    CommandType_UPDATE = 14
    CommandType_ERROR = 15
    CommandType_FINISHED = 16
    CommandType_READY = 17


class AlgoPairOrder(object):
    def __init__(self,
                 algoStrategyName,
                 strategyOrderId,
                 pairInstrumentKey,
                 baseAsset,
                 activePriceTakerPct,
                 activePriceMakerPct,
                 activeAccountId,
                 activeDriveType,
                 passivePriceTakerPct,
                 passivePriceMakerPct,
                 passiveAccountId,
                 passiveDriveType,
                 passiveVolumePct,
                 ttTargetVolume,
                 mtTargetVolume,
                 minVolume,
                 ttOLStartSpread: float=-1,
                 ttOLEndSpread: float=-1,
                 ttOLStartVolume: float=0,
                 ttOLEndVolume: float=0,
                 ttCLStartSpread: float=1,
                 ttCLEndSpread: float=1,
                 ttCLStartVolume: float=0,
                 ttCLEndVolume: float=0,
                 ttOSStartSpread: float=1,
                 ttOSEndSpread: float=1,
                 ttOSStartVolume: float=0,
                 ttOSEndVolume: float=0,
                 ttCSStartSpread: float=-1,
                 ttCSEndSpread: float=-1,
                 ttCSStartVolume: float=0,
                 ttCSEndVolume: float=0,
                 mtOLStartSpread: float=-1,
                 mtOLEndSpread: float=-1,
                 mtOLStartVolume: float=0,
                 mtOLEndVolume: float=0,
                 mtCLStartSpread: float=1,
                 mtCLEndSpread: float=1,
                 mtCLStartVolume: float=0,
                 mtCLEndVolume: float=0,
                 mtOSStartSpread: float=1,
                 mtOSEndSpread: float=1,
                 mtOSStartVolume: float=0,
                 mtOSEndVolume: float=0,
                 mtCSStartSpread: float=-1,
                 mtCSEndSpread: float=-1,
                 mtCSStartVolume: float=0,
                 mtCSEndVolume: float=0,
                 ttOLSwitch: bool = False,
                 ttCLSwitch: bool = False,
                 ttOSSwitch: bool = False,
                 ttCSSwitch: bool = False,
                 mtOLSwitch: bool = False,
                 mtCLSwitch: bool = False,
                 mtOSSwitch: bool = False,
                 mtCSSwitch: bool = False,
                 profitSwitch: bool = False,
                 profitPct: float = 0.0002,
                 activePriceTickFlag: bool=False,
                 activePriceTickNum: int= 0,
                 passivePriceTickFlag: bool=False,
                 passivePriceTickNum: int= 0,
                 activeMakerFeeRate: float=0.001,
                 activeTakerFeeRate: float=0.002,
                 passiveMakerFeeRate: float=0.001,
                 passiveTakerFeeRate: float=0.002,
                 activeTakerSlippage: float=0.0005,
                 activeMakerSlippage: float=0,
                 passiveTakerSlippage: float=0.0005,
                 passiveMakerSlippage: float=0,
                 maxMTOrderSize: float=1,
                 maxTTOrderSize: float=1,
                 pairActiveTotalPrice: float=-1,
                 pairTotalVolume: float=0,
                 pairPassiveTotalPrice: float=-1,
                 activeMakerCancelOrderTime: float=1000000 * 3600,
                 activeTakerCancelOrderTime: float=1000000,
                 passiveMakerCancelOrderTime: float=30000000,
                 passiveTakerCancelOrderTime: float=1000000,
                 activePassiveCancelOrderPct: float=0.0002,
                 activeMakerCancelOrderPct: float=0.0002,
                 activeTakerCancelOrderPct: float=0.0002,
                 passiveMakerCancelOrderPct: float=0.0002,
                 passiveTakerCancelOrderPct: float=0.0002,
                 mtRebalanceSwitch: bool=True,
                 ttRebalanceSwitch: bool=True,
                 mtRebalanceFlag: bool=False,
                 ttRebalanceFlag: bool=False,
                 mtPriceTrendProtectFlag: bool=True,
                 ttPriceTrendProtectFlag: bool=True,
                 activeOrderType: OrderType = OrderType.OrderType_LIMIT,
                 passiveOrderType: OrderType = OrderType.OrderType_LIMIT,
                 targetSpreadType: TargetSpreadPrice = TargetSpreadPrice.TargetSpreadPrice_NOW,
                 ):
        self.algoType = AlgoType.AlgoType_PairTrading
        self.targetSpreadType = targetSpreadType
        self.activeVolumeCalcualteType = ActiveVolumeCalcualteType.ActiveVolumeCalcualteType_PassiveVolumePct

        self.algoStrategyName = algoStrategyName
        self.pairInstrumentKey = pairInstrumentKey
        self.baseAsset = baseAsset
        self.activePriceTakerPct = activePriceTakerPct
        self.activePriceMakerPct = activePriceMakerPct
        self.activeAccountId = activeAccountId
        self.activeDriveType = activeDriveType  # DriveType_BOTH
        self.activeDepthMakerCheck = True
        self.activeDepthTakerCheck = True
        self.activeOrderType = activeOrderType

        self.passivePriceTakerPct = passivePriceTakerPct
        self.passivePriceMakerPct = passivePriceMakerPct
        self.passiveAccountId = passiveAccountId
        self.passiveDriveType = passiveDriveType  # DriveType_BOTH
        self.passiveDepthMakerCheck = True
        self.passiveDepthTakerCheck = True
        self.passiveOrderType = passiveOrderType

        self.passiveVolumePct = passiveVolumePct

        self.activeMakerCancelOrderTime = activeMakerCancelOrderTime
        self.activeTakerCancelOrderTime = activeTakerCancelOrderTime
        self.passiveMakerCancelOrderTime = passiveMakerCancelOrderTime
        self.passiveTakerCancelOrderTime = passiveTakerCancelOrderTime
        self.activePassiveCancelOrderPct = activePassiveCancelOrderPct
        self.activeMakerCancelOrderPct = activeMakerCancelOrderPct
        self.activeTakerCancelOrderPct = activeTakerCancelOrderPct
        self.passiveMakerCancelOrderPct = passiveMakerCancelOrderPct
        self.passiveTakerCancelOrderPct = passiveTakerCancelOrderPct

        self.activeMakerFeeRate = activeMakerFeeRate
        self.activeTakerFeeRate = activeTakerFeeRate
        self.passiveMakerFeeRate = passiveMakerFeeRate
        self.passiveTakerFeeRate = passiveTakerFeeRate
        self.activeTakerSlippage = activeTakerSlippage
        self.activeMakerSlippage = activeMakerSlippage
        self.passiveTakerSlippage = passiveTakerSlippage
        self.passiveMakerSlippage = passiveMakerSlippage

        self.pairActiveTotalPrice = pairActiveTotalPrice
        self.pairTotalVolume = pairTotalVolume
        self.pairPassiveTotalPrice = pairPassiveTotalPrice
        self.maxMTOrderSize = maxMTOrderSize
        self.maxTTOrderSize = maxTTOrderSize

        self.activeInstrumentKey = pairInstrumentKey.split('|')[0]
        self.passiveInstrumentKey = pairInstrumentKey.split('|')[1]

        self.ttTargetVolume = ttTargetVolume
        self.mtTargetVolume = mtTargetVolume
        self.minVolume = minVolume
        self.profitSwitch = profitSwitch
        self.profitPct = profitPct

        self.activePriceTickFlag = activePriceTickFlag
        self.activePriceTickNum = activePriceTickNum
        self.passivePriceTickFlag = passivePriceTickFlag
        self.passivePriceTickNum = passivePriceTickNum
        self.ttOLSwitch = ttOLSwitch
        self.ttCLSwitch = ttCLSwitch
        self.ttOSSwitch = ttOSSwitch
        self.ttCSSwitch = ttCSSwitch
        self.mtOLSwitch = mtOLSwitch
        self.mtCLSwitch = mtCLSwitch
        self.mtOSSwitch = mtOSSwitch
        self.mtCSSwitch = mtCSSwitch

        self.ttOLStartSpread = ttOLStartSpread
        self.ttOLEndSpread = ttOLEndSpread
        self.ttOLStartVolume = ttOLStartVolume
        self.ttOLEndVolume = ttOLEndVolume

        self.ttCLStartSpread = ttCLStartSpread
        self.ttCLEndSpread = ttCLEndSpread
        self.ttCLStartVolume = ttCLStartVolume
        self.ttCLEndVolume = ttCLEndVolume

        self.ttOSStartSpread = ttOSStartSpread
        self.ttOSEndSpread = ttOSEndSpread
        self.ttOSStartVolume = ttOSStartVolume
        self.ttOSEndVolume = ttOSEndVolume

        self.ttCSStartSpread = ttCSStartSpread
        self.ttCSEndSpread = ttCSEndSpread
        self.ttCSStartVolume = ttCSStartVolume
        self.ttCSEndVolume = ttCSEndVolume

        self.mtOLStartSpread = mtOLStartSpread
        self.mtOLEndSpread = mtOLEndSpread
        self.mtOLStartVolume = mtOLStartVolume
        self.mtOLEndVolume = mtOLEndVolume

        self.mtCLStartSpread = mtCLStartSpread
        self.mtCLEndSpread = mtCLEndSpread
        self.mtCLStartVolume = mtCLStartVolume
        self.mtCLEndVolume = mtCLEndVolume

        self.mtOSStartSpread = mtOSStartSpread
        self.mtOSEndSpread = mtOSEndSpread
        self.mtOSStartVolume = mtOSStartVolume
        self.mtOSEndVolume = mtOSEndVolume

        self.mtCSStartSpread = mtCSStartSpread
        self.mtCSEndSpread = mtCSEndSpread
        self.mtCSStartVolume = mtCSStartVolume
        self.mtCSEndVolume = mtCSEndVolume

        self.mtRebalanceSwitch = mtRebalanceSwitch
        self.ttRebalanceSwitch = ttRebalanceSwitch
        self.mtRebalanceFlag = mtRebalanceFlag
        self.ttRebalanceFlag = ttRebalanceFlag
        self.mtPriceTrendProtectFlag = mtPriceTrendProtectFlag
        self.ttPriceTrendProtectFlag = ttPriceTrendProtectFlag
        self.strategyOrderId = strategyOrderId
        self.systemOrderId = 0
        self.updateTime = datetime.utcnow().strftime("%b %d %Y %H:%M:%S.%f")
        self.orderStatus = CommandType.CommandType_New
        self.orderStatusSeries = [(self.updateTime, self.orderStatus)]


class AlgoFishingOrder(object):
    def __init__(self,
                 algoStrategyName,
                 strategyOrderId,
                 pairInstrumentKey,
                 baseAsset,
                 activePriceTakerPct,
                 activePriceMakerPct,
                 activeAccountId,
                 activeDriveType,
                 passivePriceTakerPct,
                 passivePriceMakerPct,
                 passiveAccountId,
                 passiveDriveType,
                 passiveVolumePct,
                 ttTargetVolume,
                 mtTargetVolume,
                 minVolume,
                 fishingSlippagePct,
                 ttOLStartSpread: float=-1,
                 ttOLEndSpread: float=-1,
                 ttOLStartVolume: float=0,
                 ttOLEndVolume: float=0,
                 ttCLStartSpread: float=1,
                 ttCLEndSpread: float=1,
                 ttCLStartVolume: float=0,
                 ttCLEndVolume: float=0,
                 ttOSStartSpread: float=1,
                 ttOSEndSpread: float=1,
                 ttOSStartVolume: float=0,
                 ttOSEndVolume: float=0,
                 ttCSStartSpread: float=-1,
                 ttCSEndSpread: float=-1,
                 ttCSStartVolume: float=0,
                 ttCSEndVolume: float=0,
                 mtOLStartSpread: float=-1,
                 mtOLEndSpread: float=-1,
                 mtOLStartVolume: float=0,
                 mtOLEndVolume: float=0,
                 mtCLStartSpread: float=1,
                 mtCLEndSpread: float=1,
                 mtCLStartVolume: float=0,
                 mtCLEndVolume: float=0,
                 mtOSStartSpread: float=1,
                 mtOSEndSpread: float=1,
                 mtOSStartVolume: float=0,
                 mtOSEndVolume: float=0,
                 mtCSStartSpread: float=-1,
                 mtCSEndSpread: float=-1,
                 mtCSStartVolume: float=0,
                 mtCSEndVolume: float=0,
                 ttOLSwitch: bool = False,
                 ttCLSwitch: bool = False,
                 ttOSSwitch: bool = False,
                 ttCSSwitch: bool = False,
                 mtOLSwitch: bool = False,
                 mtCLSwitch: bool = False,
                 mtOSSwitch: bool = False,
                 mtCSSwitch: bool = False,
                 profitSwitch: bool = False,
                 profitPct: float = 0.0002,
                 activePriceTickFlag: bool=False,
                 activePriceTickNum: int= 0,
                 passivePriceTickFlag: bool=False,
                 passivePriceTickNum: int= 0,
                 activeMakerFeeRate: float=0.001,
                 activeTakerFeeRate: float=0.002,
                 passiveMakerFeeRate: float=0.001,
                 passiveTakerFeeRate: float=0.002,
                 activeTakerSlippage: float=0.0005,
                 activeMakerSlippage: float=0,
                 passiveTakerSlippage: float=0.0005,
                 passiveMakerSlippage: float=0,
                 maxMTOrderSize: float=1,
                 maxTTOrderSize: float=1,
                 pairActiveTotalPrice: float=-1,
                 pairTotalVolume: float=0,
                 pairPassiveTotalPrice: float=-1,
                 activeMakerCancelOrderTime: float=1000000 * 3600,
                 activeTakerCancelOrderTime: float=1000000,
                 passiveMakerCancelOrderTime: float=30000000,
                 passiveTakerCancelOrderTime: float=1000000,
                 activePassiveCancelOrderPct: float=0.0002,
                 activeMakerCancelOrderPct: float=0.0002,
                 activeTakerCancelOrderPct: float=0.0002,
                 passiveMakerCancelOrderPct: float=0.0002,
                 passiveTakerCancelOrderPct: float=0.0002,
                 mtRebalanceSwitch: bool=True,
                 ttRebalanceSwitch: bool=True,
                 mtRebalanceFlag: bool = False,
                 ttRebalanceFlag: bool = False,
                 mtPriceTrendProtectFlag: bool = True,
                 ttPriceTrendProtectFlag: bool = True,
                 activeOrderType: OrderType = OrderType.OrderType_LIMIT,
                 passiveOrderType: OrderType = OrderType.OrderType_LIMIT,
                 targetSpreadType: TargetSpreadPrice = TargetSpreadPrice.TargetSpreadPrice_NOW,
                 ):
        self.algoType = AlgoType.AlgoType_FishingTrading
        self.targetSpreadType = targetSpreadType
        self.activeVolumeCalcualteType = ActiveVolumeCalcualteType.ActiveVolumeCalcualteType_PassiveVolumePct
        self.fishingSlippagePct = fishingSlippagePct
        self.algoStrategyName = algoStrategyName
        self.pairInstrumentKey = pairInstrumentKey
        self.baseAsset = baseAsset
        self.activePriceTakerPct = activePriceTakerPct
        self.activePriceMakerPct = activePriceMakerPct
        self.activeAccountId = activeAccountId
        self.activeDriveType = activeDriveType  # DriveType_BOTH
        self.activeDepthMakerCheck = True
        self.activeDepthTakerCheck = True
        self.activeOrderType = activeOrderType

        self.passivePriceTakerPct = passivePriceTakerPct
        self.passivePriceMakerPct = passivePriceMakerPct
        self.passiveAccountId = passiveAccountId
        self.passiveDriveType = passiveDriveType  # DriveType_BOTH
        self.passiveDepthMakerCheck = True
        self.passiveDepthTakerCheck = True
        self.passiveOrderType = passiveOrderType

        self.passiveVolumePct = passiveVolumePct

        self.activeMakerCancelOrderTime = activeMakerCancelOrderTime
        self.activeTakerCancelOrderTime = activeTakerCancelOrderTime
        self.passiveMakerCancelOrderTime = passiveMakerCancelOrderTime
        self.passiveTakerCancelOrderTime = passiveTakerCancelOrderTime
        self.activePassiveCancelOrderPct = activePassiveCancelOrderPct
        self.activeMakerCancelOrderPct = activeMakerCancelOrderPct
        self.activeTakerCancelOrderPct = activeTakerCancelOrderPct
        self.passiveMakerCancelOrderPct = passiveMakerCancelOrderPct
        self.passiveTakerCancelOrderPct = passiveTakerCancelOrderPct

        self.activeMakerFeeRate = activeMakerFeeRate
        self.activeTakerFeeRate = activeTakerFeeRate
        self.passiveMakerFeeRate = passiveMakerFeeRate
        self.passiveTakerFeeRate = passiveTakerFeeRate
        self.activeTakerSlippage = activeTakerSlippage
        self.activeMakerSlippage = activeMakerSlippage
        self.passiveTakerSlippage = passiveTakerSlippage
        self.passiveMakerSlippage = passiveMakerSlippage

        self.pairActiveTotalPrice = pairActiveTotalPrice
        self.pairTotalVolume = pairTotalVolume
        self.pairPassiveTotalPrice = pairPassiveTotalPrice
        self.maxMTOrderSize = maxMTOrderSize
        self.maxTTOrderSize = maxTTOrderSize

        self.activeInstrumentKey = pairInstrumentKey.split('|')[0]
        self.passiveInstrumentKey = pairInstrumentKey.split('|')[1]

        self.ttTargetVolume = ttTargetVolume
        self.mtTargetVolume = mtTargetVolume
        self.minVolume = minVolume
        self.profitSwitch = profitSwitch
        self.profitPct = profitPct

        self.activePriceTickFlag = activePriceTickFlag
        self.activePriceTickNum = activePriceTickNum
        self.passivePriceTickFlag = passivePriceTickFlag
        self.passivePriceTickNum = passivePriceTickNum
        self.ttOLSwitch = ttOLSwitch
        self.ttCLSwitch = ttCLSwitch
        self.ttOSSwitch = ttOSSwitch
        self.ttCSSwitch = ttCSSwitch
        self.mtOLSwitch = mtOLSwitch
        self.mtCLSwitch = mtCLSwitch
        self.mtOSSwitch = mtOSSwitch
        self.mtCSSwitch = mtCSSwitch

        self.ttOLStartSpread = ttOLStartSpread
        self.ttOLEndSpread = ttOLEndSpread
        self.ttOLStartVolume = ttOLStartVolume
        self.ttOLEndVolume = ttOLEndVolume

        self.ttCLStartSpread = ttCLStartSpread
        self.ttCLEndSpread = ttCLEndSpread
        self.ttCLStartVolume = ttCLStartVolume
        self.ttCLEndVolume = ttCLEndVolume

        self.ttOSStartSpread = ttOSStartSpread
        self.ttOSEndSpread = ttOSEndSpread
        self.ttOSStartVolume = ttOSStartVolume
        self.ttOSEndVolume = ttOSEndVolume

        self.ttCSStartSpread = ttCSStartSpread
        self.ttCSEndSpread = ttCSEndSpread
        self.ttCSStartVolume = ttCSStartVolume
        self.ttCSEndVolume = ttCSEndVolume

        self.mtOLStartSpread = mtOLStartSpread
        self.mtOLEndSpread = mtOLEndSpread
        self.mtOLStartVolume = mtOLStartVolume
        self.mtOLEndVolume = mtOLEndVolume

        self.mtCLStartSpread = mtCLStartSpread
        self.mtCLEndSpread = mtCLEndSpread
        self.mtCLStartVolume = mtCLStartVolume
        self.mtCLEndVolume = mtCLEndVolume

        self.mtOSStartSpread = mtOSStartSpread
        self.mtOSEndSpread = mtOSEndSpread
        self.mtOSStartVolume = mtOSStartVolume
        self.mtOSEndVolume = mtOSEndVolume

        self.mtCSStartSpread = mtCSStartSpread
        self.mtCSEndSpread = mtCSEndSpread
        self.mtCSStartVolume = mtCSStartVolume
        self.mtCSEndVolume = mtCSEndVolume


        self.mtRebalanceSwitch = mtRebalanceSwitch
        self.ttRebalanceSwitch = ttRebalanceSwitch
        self.mtRebalanceFlag = mtRebalanceFlag
        self.ttRebalanceFlag = ttRebalanceFlag
        self.mtPriceTrendProtectFlag = mtPriceTrendProtectFlag
        self.ttPriceTrendProtectFlag = ttPriceTrendProtectFlag

        self.strategyOrderId = strategyOrderId
        self.systemOrderId = 0
        self.updateTime = datetime.utcnow().strftime("%b %d %Y %H:%M:%S.%f")
        self.orderStatus = CommandType.CommandType_New
        self.orderStatusSeries = [(self.updateTime, self.orderStatus)]
