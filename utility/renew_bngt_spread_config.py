import sys
import os

VERSION = ''
with open('/inc/version.inc') as f:
    lines = f.readlines()
    VERSION = lines[0].split('=')[1].strip()
sys.path.append('/opt/version/' + VERSION)
sys.path.append('/opt/version/' + VERSION + '/python-libs')
import time
from securitymanager.pysecuritymanager import SecurityManager as SMC
from rich import print
from str_util import print_happy_line
from typing import Set, List, Dict, Tuple
from vn_local.trader.utility import save_json, load_json

bngt_spread_config_path = "/home/ec2-user/.yinan/bngt_spread_config.json"
# bngt_spread_config = load_json("/home/ec2-user/.yinan/bngt_spread_config.json")


host = '127.0.0.1'
port = 9379
pw = "refZa2KcTj$QjyXk"
smc = SMC(host, port, pw)

def save_txt(val, path):
    # 保存
    f = open(path, 'w')
    f.write(str(val))
    f.close()


def get_exchange_coin(exchg: str) -> Set:
    inst_type = "InstType_USDT_SWAP"
    coins: Set[str] = set()
    ok, instrument_list = smc.get_instrument_list(exchg, inst_type)
    if ok:
        for instrument in instrument_list:
            if instrument not in coins:
                coins.add(instrument)
    return coins


def get_cross_coin(exchgA, exchgB) -> Tuple:
    inst_type = "InstType_USDT_SWAP"
    cross_coin: Dict[str, Dict[str, float]] = {}
    coin_config: Dict[str, Dict[str, float]] = {}
    cross_coin_set = get_exchange_coin(exchgA) & get_exchange_coin(exchgB)
    for coin in cross_coin_set:
        min_volume = 0
        _dict = {}
        _config_dict = {}
        for exchg in {exchgA, exchgB}:
            ok, instrument_info = smc.get_instrument_info(exchg, inst_type, coin)
            if ok:
                _dict[exchg] = instrument_info['tickSize']
                cross_coin[coin] = _dict

                if exchg == exchgA:
                    min_volume = max(min_volume, instrument_info['value'])
                    _config_dict["A"] = 1 / instrument_info["value"]
                    _config_dict["min_volume"] = min_volume
                else:
                    min_volume = max(min_volume, instrument_info['lotSize'])
                    _config_dict["B"] = -1
                    _config_dict["min_volume"] = min_volume

                coin_config[coin] = _config_dict
    return cross_coin, coin_config


def renew_bngt_spread():
    cross_coin, coin_config = get_cross_coin("GATEIO", "BINANCE")
    bngt_spread_config = {}
    for k,v in coin_config.items():
        key = k.split("-")[0].lower()
        A = v["A"]
        B = v["B"]
        min_volume = v["min_volume"]
        bngt_spread_config[key] = {"A": A, "B": B, "min_volume": min_volume}
    save_json(bngt_spread_config_path, bngt_spread_config)

