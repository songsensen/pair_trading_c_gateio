# version
import sys
import os
VERSION = ''
with open('/inc/version.inc') as f:
    lines = f.readlines()
    VERSION = lines[0].split('=')[1].strip()
sys.path.append('/opt/version/'+VERSION)
sys.path.append('/opt/version/'+VERSION+'/python-libs')
from securitymanager.pysecuritymanager import SecurityManager as SMC
import math


def check_instruments_config(instruments_config, instrument_key_list):
    if instruments_config is None:
        return False
    else:
        instrument_key_list = instrument_key_list
        for instrument_key in instrument_key_list:
            exchange = instrument_key.split(".")[0]
            instrument_type = instrument_key.split(".")[1]
            instrument = instrument_key.split(".")[2]
            if exchange in instruments_config and instrument_type in instruments_config[exchange] and instrument in instruments_config[exchange][instrument_type]:
                pass
            else:
                return False
        return True


def get_instruments_config(instrument_key_list):
    # self.db_ip = '52.198.74.165'  # 行情ip
    # self.db_port = 9379  # 行情port
    # 生成smc实例
    smc = SMC(ip='127.0.0.1', port=9379, passwd='refZa2KcTj$QjyXk')
    # 初始化instruments_config
    instruments_config = dict()
    # ok, instrument_info = smc.get_instrument_info('BINANCE', 'SWAP', 'IMX-USDT')
    for instrument_key in instrument_key_list:
        exchange = instrument_key.split(".")[0]
        instrument_type = instrument_key.split(".")[1]
        instrument = instrument_key.split(".")[2]
        ok, instrument_info = smc.get_instrument_info(exchange, instrument_type, instrument)
        if ok is True:
            # config instruments_config dict
            if exchange not in instruments_config.keys():
                instruments_config[exchange] = dict()
            if instrument_type not in instruments_config[exchange].keys():
                instruments_config[exchange][instrument_type] = dict()
            if instrument not in instruments_config[exchange][instrument_type].keys():
                instruments_config[exchange][instrument_type][instrument] = dict()
            # config instruments_config info
            if instrument_type in ["SPOT", "InstType_SPOT"]:
                instruments_config[exchange][instrument_type][instrument]["origin_instrument"] = instrument_info["originInstId"]
                instruments_config[exchange][instrument_type][instrument]["left"] = instrument_info["base"]
                instruments_config[exchange][instrument_type][instrument]["right"] = instrument_info["quote"]
                instruments_config[exchange][instrument_type][instrument]["real_left"] = instrument_info["base"]
                instruments_config[exchange][instrument_type][instrument]["real_right"] = instrument_info["quote"]
                instruments_config[exchange][instrument_type][instrument]["leverage"] = 1
                instruments_config[exchange][instrument_type][instrument]["calculate_type"] = 0
                instruments_config[exchange][instrument_type][instrument]["multiple"] = 1
                instruments_config[exchange][instrument_type][instrument]["minmove"] = instrument_info["tickSize"]
                instruments_config[exchange][instrument_type][instrument]["minmove_decimal"] = max(0, -math.floor(math.log10(instrument_info["tickSize"])))
                instruments_config[exchange][instrument_type][instrument]["minvolume"] = instrument_info["lotSize"]
                instruments_config[exchange][instrument_type][instrument]["minvolume_decimal"] = max(0, -math.floor(math.log10(instrument_info["lotSize"])))
                instruments_config[exchange][instrument_type][instrument]["maker_fee"] = 0
                instruments_config[exchange][instrument_type][instrument]["taker_fee"] = 0
                instruments_config[exchange][instrument_type][instrument]["long_fee_currency"] = instrument_info["base"]
                instruments_config[exchange][instrument_type][instrument]["short_fee_currency"] = instrument_info["quote"]
                instruments_config[exchange][instrument_type][instrument]["min_volume"] = instrument_info["minSize"]
                instruments_config[exchange][instrument_type][instrument]["min_amount"] = 10
            elif instrument_type == ["MARGIN", "InstType_MARGIN"]:
                pass
            elif instrument_type in ["FUTURES", "InstType_USDT_FUTURES", "InstType_C_FUTURES"]:
                instruments_config[exchange][instrument_type][instrument]["origin_instrument"] = instrument_info["originInstId"]
                instruments_config[exchange][instrument_type][instrument]["margin"] = instrument_info["margin"]
                instruments_config[exchange][instrument_type][instrument]["left"] = instrument_info["margin"]
                instruments_config[exchange][instrument_type][instrument]["right"] = instrument_info["margin"]
                instruments_config[exchange][instrument_type][instrument]["real_left"] = instrument_info["base"]
                instruments_config[exchange][instrument_type][instrument]["real_right"] = instrument_info["quote"]
                instruments_config[exchange][instrument_type][instrument]["settle_asset"] = instrument_info["margin"]
                if "lever" in instrument_info.keys():
                    instruments_config[exchange][instrument_type][instrument]["leverage"] = instrument_info["lever"]
                else:
                    instruments_config[exchange][instrument_type][instrument]["leverage"] = 5
                if instrument_info["margin"] == instrument_info["quote"]:
                    instruments_config[exchange][instrument_type][instrument]["calculate_type"] = 0
                elif instrument_info["margin"] == instrument_info["base"]:
                    instruments_config[exchange][instrument_type][instrument]["calculate_type"] = 1
                else:
                    instruments_config[exchange][instrument_type][instrument]["calculate_type"] = 999
                instruments_config[exchange][instrument_type][instrument]["delivery_time"] = instrument_info["deliveryDate"]
                instruments_config[exchange][instrument_type][instrument]["multiple"] = instrument_info["value"]
                instruments_config[exchange][instrument_type][instrument]["minmove"] = instrument_info["tickSize"]
                instruments_config[exchange][instrument_type][instrument]["minmove_decimal"] = max(0, -math.floor(math.log10(instrument_info["tickSize"])))
                instruments_config[exchange][instrument_type][instrument]["minvolume"] = instrument_info["lotSize"]
                instruments_config[exchange][instrument_type][instrument]["minvolume_decimal"] = max(0, -math.floor(math.log10(instrument_info["lotSize"])))
                instruments_config[exchange][instrument_type][instrument]["maker_fee"] = 0
                instruments_config[exchange][instrument_type][instrument]["taker_fee"] = 0
                instruments_config[exchange][instrument_type][instrument]["long_fee_currency"] = instrument_info["margin"]
                instruments_config[exchange][instrument_type][instrument]["short_fee_currency"] = instrument_info["margin"]
                instruments_config[exchange][instrument_type][instrument]["min_volume"] = instrument_info["minSize"]
                if instrument_info["quote"] in ["USD", "USDT", "USDC", "BUSD"]:
                    instruments_config[exchange][instrument_type][instrument]["min_amount"] = 10
                else:
                    instruments_config[exchange][instrument_type][instrument]["min_amount"] = 10
            elif instrument_type in ["SWAP", "InstType_USDT_SWAP", "InstType_BUSD_SWAP", "InstType_C_SWAP"]:
                if abs(instrument_info['value']) < 0.00000001:
                    # 发生过乘数为0的情况, 这时候属于错误
                    instruments_config = {}
                    return
                instruments_config[exchange][instrument_type][instrument]["origin_instrument"] = instrument_info["originInstId"]
                instruments_config[exchange][instrument_type][instrument]["margin"] = instrument_info["margin"]
                instruments_config[exchange][instrument_type][instrument]["left"] = instrument_info["margin"]
                instruments_config[exchange][instrument_type][instrument]["right"] = instrument_info["margin"]
                instruments_config[exchange][instrument_type][instrument]["real_left"] = instrument_info["base"]
                instruments_config[exchange][instrument_type][instrument]["real_right"] = instrument_info["quote"]
                instruments_config[exchange][instrument_type][instrument]["settle_asset"] = instrument_info["margin"]
                if "lever" in instrument_info.keys():
                    instruments_config[exchange][instrument_type][instrument]["leverage"] = instrument_info["lever"]
                else:
                    instruments_config[exchange][instrument_type][instrument]["leverage"] = 5
                if instrument_info["margin"] == instrument_info["quote"]:
                    instruments_config[exchange][instrument_type][instrument]["calculate_type"] = 0
                elif instrument_info["margin"] == instrument_info["base"]:
                    instruments_config[exchange][instrument_type][instrument]["calculate_type"] = 1
                else:
                    instruments_config[exchange][instrument_type][instrument]["calculate_type"] = 999
                if exchange == 'GATEIO' and instrument_type in ['InstType_C_FUTURES', 'InstType_C_SWAP']:
                    instruments_config[exchange][instrument_type][instrument]["multiple"] = instrument_info["multipleVolume"]
                else:
                    instruments_config[exchange][instrument_type][instrument]["multiple"] = instrument_info["value"]
                instruments_config[exchange][instrument_type][instrument]["minmove"] = instrument_info["tickSize"]
                instruments_config[exchange][instrument_type][instrument]["minmove_decimal"] = max(0, -math.floor(math.log10(instrument_info["tickSize"])))
                instruments_config[exchange][instrument_type][instrument]["minvolume"] = instrument_info["lotSize"]
                instruments_config[exchange][instrument_type][instrument]["minvolume_decimal"] = max(0, -math.floor(math.log10(instrument_info["lotSize"])))
                instruments_config[exchange][instrument_type][instrument]["maker_fee"] = 0
                instruments_config[exchange][instrument_type][instrument]["taker_fee"] = 0
                instruments_config[exchange][instrument_type][instrument]["long_fee_currency"] = instrument_info["margin"]
                instruments_config[exchange][instrument_type][instrument]["short_fee_currency"] = instrument_info["margin"]
                instruments_config[exchange][instrument_type][instrument]["min_volume"] = instrument_info["minSize"]
                if instrument_info["quote"] in ["USD", "USDT", "USDC", "BUSD"]:
                    instruments_config[exchange][instrument_type][instrument]["min_amount"] = 10
                else:
                    instruments_config[exchange][instrument_type][instrument]["min_amount"] = 10

            elif instrument_type == "OPTION":
                pass
            if abs(instruments_config[exchange][instrument_type][instrument]["multiple"]) < 0.00000001:
                # 发生过乘数为0的情况, 这时候属于错误
                instruments_config = {}
                return
        else:
            print("failed to get instrument info: " + exchange + "|" + instrument + "|" + instrument_type)
    return instruments_config


def get_instrument_config(instrument_key, instruments_config):
    # print('get_instrument_config')
    instrument_key_split = instrument_key.split(".")
    if instrument_key_split[0] in instruments_config:
        if instrument_key_split[1] in instruments_config[instrument_key_split[0]]:
            if instrument_key_split[2] in instruments_config[instrument_key_split[0]][instrument_key_split[1]]:
                return instruments_config[instrument_key_split[0]][instrument_key_split[1]][instrument_key_split[2]]
            else:
                return None
        return None
    return None

# def get_fee_info():
#     fee_info = dict()
#     for exchange, type_dict in instruments_config.items():
#         fee_info[exchange] = dict()
#         for type, instrument_dict in type_dict.items():
#             for instrument, instrument_info in instrument_dict.items():
#                 fee_info[exchange][instrument] = (instruments_config[exchange][type][instrument]['taker_fee'], instruments_config[exchange][type][instrument]['maker_fee'], float("inf"), float("inf"), 0, 0)
#     return fee_info