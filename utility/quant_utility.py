import sys
sys.path.append('..')
from datetime import datetime
import os
import sys
import math
import time
import copy
import json


def add_attribute_by_dict(input_obj, input_dict):
    for key, value in input_dict.items():
        setattr(input_obj, key, value)


def save_dict_to_file(file_name, input_dict: dict):
    try:
        fout = open(file_name, "w")
        if input_dict is not None:
            # print(input_dict)
            # print(json.dumps(input_dict))
            fout.write(f'{json.dumps(input_dict)}')
        fout.close()
    except:
        exc_type, exc_obj, exc_tb = sys.exc_info()
        fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
        print(exc_type, fname, exc_tb.tb_lineno)


def load_file_to_dict(file_name):
    if not os.path.exists(file_name):
        return
    fin = open(file_name, "r")
    dict_output = json.loads(fin.read())
    fin.close()
    return dict_output

def load_file_to_list(file_name):
    file = open(file_name, 'r')
    output_list = []
    for line in file.readlines():
        line = line.strip('\n')
        output_list.append(line)
    file.close()
    return output_list

def str2datetime(input_str: str):
    return datetime.strptime(input_str[0:min(26, len(input_str))], '%Y-%m-%d %H:%M:%S.%f')


def datetime2str(input_datetime: datetime):
    return datetime.strftime(input_datetime, '%Y-%m-%d %H:%M:%S.%f')


def time_span(start_time, end_time):
    if not isinstance(start_time, datetime):
        start_time = datetime.strptime(start_time, "%Y-%m-%d %H:%M:%S.%f")
    if not isinstance(end_time, datetime):
        end_time = datetime.strptime(end_time, "%Y-%m-%d %H:%M:%S.%f")
    cal_time = end_time - start_time
    ret_time = (cal_time.days * 24 * 60 * 60 * 1000000 + cal_time.seconds * 1000000 + cal_time.microseconds) / 1000
    return ret_time


def timestamp2datetime(timestamp_input):
    return datetime.fromtimestamp(timestamp_input)


def datetime2timestap(datetime_input):
    return datetime_input.timestamp


def diff_periods(pre_datetime, cur_datetime, period):
    if cur_datetime is None or pre_datetime is None or cur_datetime < pre_datetime:
        return 0
    cur_periods = math.floor(cur_datetime.timestamp() / period)
    pre_periods = math.floor(pre_datetime.timestamp() / period)
    # cur_periods = int(cur_datetime.timestamp() / period)
    # pre_periods = int(pre_datetime.timestamp() / period)
    return cur_periods - pre_periods


def get_period_datetime(cur_datetime, period):
    return timestamp2datetime(math.floor(cur_datetime.timestamp() / period) * period)

# def get_period_datetime(cur_datetime, period):
#     return timestamp2datetime((int((cur_datetime.timestamp()*1000000 - 1) / (period * 1000000)) + 1) * period)


def get_shift_period_datetime(cur_datetime, period, shift_period):
    return timestamp2datetime((math.floor(cur_datetime.timestamp() / period) + shift_period) * period)
# def get_shift_period_datetime(cur_datetime, period, shift_period):
#     return timestamp2datetime((int((cur_datetime.timestamp()*1000000 - 1) / (period * 1000000)) + 1 + shift_period) * period)


def lt(left, right):
    return (left - right) < - 0.000000001


def gt(left, right):
    return (left - right) > + 0.000000001


def eq(left, right):
    return abs(left - right) < 0.000000001


def le(left, right):
    return (left - right) < 0.000000001


def ge(left, right):
    return (left - right) > - 0.000000001

def object_to_dict(obj) -> dict:
    obj_dict = {}
    obj_dict.update(obj.__dict__)
    return obj_dict

def sort_dict_by_key(input_dict, key, if_reverse):
    if if_reverse is True:
        output_dict = sorted(input_dict, key=lambda e: e.__getitem__(key), reverse=if_reverse)
    else:
        output_dict = sorted(input_dict, key=lambda e: e.__getitem__(key))
    return output_dict

def sort_obj_list(obj_list: list, obj_attribute: str, sort_type: str):
    # print(obj_list)
    # print(obj_attribute)
    # print(sort_type)
    # for item in obj_list:
    #     print(getattr(item, obj_attribute) * 10000)
    if len(obj_list) > 0:
        if sort_type == "ascend":
            obj_list.sort(key=lambda obj: getattr(obj, obj_attribute), reverse=False)
        elif sort_type == "descend":
            obj_list.sort(key=lambda obj: getattr(obj, obj_attribute), reverse=True)


def get_round_price(price: float, instrument_key: str, instruments_config):
    minmove = instruments_config[instrument_key.split("|")[0]][instrument_key.split("|")[2]][instrument_key.split("|")[1]]["minmove"]
    minvolume_d = \
    instruments_config[instrument_key.split("|")[0]][instrument_key.split("|")[2]][instrument_key.split("|")[1]][
        "minmove_decimal"]
    return round(round(price/minmove) * minmove, minvolume_d)


def get_ceil_price(price: float, instrument_key: str, instruments_config):
    minmove = instruments_config[instrument_key.split("|")[0]][instrument_key.split("|")[2]][instrument_key.split("|")[1]]["minmove"]
    minvolume_d = \
    instruments_config[instrument_key.split("|")[0]][instrument_key.split("|")[2]][instrument_key.split("|")[1]][
        "minmove_decimal"]
    return round(math.ceil(price/minmove - 0.000001) * minmove, minvolume_d)


def get_floor_price(price: float, instrument_key: str, instruments_config):
    minmove = instruments_config[instrument_key.split("|")[0]][instrument_key.split("|")[2]][instrument_key.split("|")[1]]["minmove"]
    minvolume_d = \
    instruments_config[instrument_key.split("|")[0]][instrument_key.split("|")[2]][instrument_key.split("|")[1]][
        "minmove_decimal"]
    return round(math.floor(price/minmove + 0.000001) * minmove, minvolume_d)


def get_ceil_volume(volume: float, instrument_key: str, instruments_config):
    minvolume = instruments_config[instrument_key.split("|")[0]][instrument_key.split("|")[2]][instrument_key.split("|")[1]]["minvolume"]
    minvolume_d = \
    instruments_config[instrument_key.split("|")[0]][instrument_key.split("|")[2]][instrument_key.split("|")[1]][
        "minvolume_decimal"]
    return round(math.ceil(volume/minvolume - 0.000001) * minvolume, minvolume_d)


def get_floor_volume(volume: float, instrument_key: str, instruments_config):
    # print('get_floor_volume')
    minvolume = instruments_config[instrument_key.split("|")[0]][instrument_key.split("|")[2]][instrument_key.split("|")[1]]["minvolume"]
    minvolume_d = \
    instruments_config[instrument_key.split("|")[0]][instrument_key.split("|")[2]][instrument_key.split("|")[1]][
        "minvolume_decimal"]
    return round(math.floor(volume/minvolume + 0.000001) * minvolume, minvolume_d)


def get_round_volume(volume: float, instrument_key: str, instruments_config):
    minvolume = instruments_config[instrument_key.split("|")[0]][instrument_key.split("|")[2]][instrument_key.split("|")[1]]["minvolume"]
    minvolume_d = instruments_config[instrument_key.split("|")[0]][instrument_key.split("|")[2]][instrument_key.split("|")[1]]["minvolume_decimal"]
    return round(round(volume/minvolume) * minvolume, minvolume_d)


