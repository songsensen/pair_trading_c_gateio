import sys
VERSION=''
with open('/inc/version.inc') as f:
    lines = f.readlines()
    VERSION = lines[0].split('=')[1].strip()
sys.path.append('/opt/version/'+VERSION)
sys.path.append('/opt/version/'+VERSION+'/python-libs')

from data_struct import ExchangeType, InstType, OrderType, OffsetFlag, Direction, OrderStatus, ApiSource  # CommandType
from constant import ExchangeTypeEnumStrConvertMap, InstTypeEnumStrConvertMap, OffsetFlagEnumStrConvertMap, OrderStatusEnumStrConvertMap,\
    DirectionEnumStrConvertMap,ApiSourceEnumStrConvertMap, OrderTypeEnumStrConvertMap
from object import Position, Balance, OrderTrade


class AccountManager:
    def __init__(self, account_list):
        self.account_list = account_list
        self.account_dict = {}
        for account_id in self.account_list:
            self.account_dict[account_id] = {}
            self.account_dict[account_id]['balance_dict'] = {}
            self.account_dict[account_id]['position_dict'] = {}

    def update_account_manager_on_balance(self, balance):
        if balance.accountId in self.account_list:
            if balance.instTypeEnum not in self.account_dict[balance.accountId]['balance_dict']:
                self.account_dict[balance.accountId]['balance_dict'][balance.instTypeEnum] = {}
            self.account_dict[balance.accountId]['balance_dict'][balance.instTypeEnum][balance.currency] = balance

    def update_account_manager_on_position(self, position):
        if position.accountId in self.account_list:
            # if position.exchangeTypeEnum not in self.account_dict[position.accountId]['position_dict']:
            #     self.account_dict[position.accountId]['position_dict'][position.exchangeTypeEnum] = {}
            # self.account_dict[position.accountId]['position_dict'][position.exchangeTypeEnum][position.exchangeTypeEnum] = position
            if position.instTypeEnum not in self.account_dict[position.accountId]['position_dict']:
                self.account_dict[position.accountId]['position_dict'][position.instTypeEnum] = {}
            self.account_dict[position.accountId]['position_dict'][position.instTypeEnum][position.instId] = position

    def calculate_usdt_swap_pnl(self):
        try:
            # InstType_USDT_SWAP
            total_pnl = 0
            float_pnl = 0
            for account_id in self.account_list:
                if InstType.InstType_USDT_SWAP in self.account_dict[account_id]['balance_dict']:
                    temp_balance = self.account_dict[account_id]['balance_dict'][InstType.InstType_USDT_SWAP]['USDT']
                    total_pnl += temp_balance.total
                    float_pnl += temp_balance.unrealizedPnl
            return total_pnl, float_pnl
        except:
            print('calculate_usdt_swap_pnl error')
            return 0, 0

    def get_target_account_usdt_swap_pnl(self, account_id):
        try:
            # InstType_USDT_SWAP
            total_pnl = 0
            float_pnl = 0
            if account_id in self.account_list and account_id in self.account_dict:
                if InstType.InstType_USDT_SWAP in self.account_dict[account_id]['balance_dict']:
                    temp_balance = self.account_dict[account_id]['balance_dict'][InstType.InstType_USDT_SWAP]['USDT']
                    total_pnl = temp_balance.total
                    float_pnl = temp_balance.unrealizedPnl
            return total_pnl, float_pnl
        except:
            print('calculate_usdt_swap_pnl error')
            return 0, 0
# class OM_Base:
#     exchangeTypeEnum: ExchangeType = ExchangeType.ExchangeType_MIN
#     instTypeEnum: InstType = InstType.InstType_MIN
#     strategyId: str = ""
#     accountId: str = ""

# class Balance(OM_Base):
#     currency: str = ""  # 币种
#     available: float = 0.0  # 可用数量
#     frozen: float = 0.0  # 冻结数量
#     unrealizedPnl: float = 0.0  # 未实现利润
#     total: float = 0.0  # 总量
#     apiSourceEnum: ApiSource = ApiSource.ApiSource_MIN  # 触发推送的来源
#     updateTime: int = 0  # 更新时戳 16位unix时戳
#
# @dataclass
# class Position(OM_Base):
#     instId: str = ""  # 交易对
#     direction: Direction = Direction.Direction_MIN  # 方向：多，空
#     volume: float = 0.0  # 持仓数量
#     maintMargin: float = 0.0  # 维持保证金
#     unrealizedPnl: float = 0.0  # 未实现pnl
#     avgPrice: float = 0.0  # 成交均价
#     liquidPrice: float = 0.0  # 清仓均价
#     markPrice: float = 0.0  # 标记价格
#     adlQuantile: float = 0.0  # adl排名
#     apiSourceEnum: ApiSource = ApiSource.ApiSource_MIN  # 触发推送的来源
#     updateTime: int = 0  # 更新时戳 16位unix时戳