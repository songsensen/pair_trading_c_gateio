import pymysql
import pandas as pd


def get_binance_funding_interval():
    connection = pymysql.connect(host='172.31.36.194', port=3306, user='root', password='Tr8EWXcvSjVwDeW%', db='rad_bp_se', charset='utf8')
    table_name = 't_binance_contract_info'
    query = f'SELECT * FROM {table_name}'
    df = pd.read_sql(query, con=connection)
    df['inst_id'] = df['inst_id'].apply(lambda x: 'BINANCE.InstType_USDT_SWAP.' + x)
    connection.close()
    return df


def get_gateio_funding_interval():
    connection = pymysql.connect(host='172.31.36.194', port=3306, user='root', password='Tr8EWXcvSjVwDeW%', db='rad_bp_se', charset='utf8')
    table_name = 't_gateio_contract_info'
    query = f'SELECT * FROM {table_name}'
    df = pd.read_sql(query, con=connection)
    df['inst_id'] = df['inst_id'].apply(lambda x: 'GATEIO.InstType_USDT_SWAP.' + x)
    connection.close()
    return df


def get_bybit_funding_interval():
    connection = pymysql.connect(host='172.31.36.194', port=3306, user='root', password='Tr8EWXcvSjVwDeW%', db='rad_bp_se', charset='utf8')
    table_name = 't_bybit_contract_info'
    query = f'SELECT * FROM {table_name}'
    df = pd.read_sql(query, con=connection)
    df['inst_id'] = df['inst_id'].apply(lambda x: 'BYBIT.InstType_USDT_SWAP.' + x)
    connection.close()
    return df


def get_bn_gt_funding_interval():
    connection = pymysql.connect(host='172.31.36.194', port=3306, user='root', password='Tr8EWXcvSjVwDeW%', db='rad_bp_se', charset='utf8')
    table_name = 't_binance_contract_info'
    query = f'SELECT * FROM {table_name}'
    df1 = pd.read_sql(query, con=connection)
    df1['inst_id'] = df1['inst_id'].apply(lambda x: 'BINANCE.InstType_USDT_SWAP.' + x)
    table_name = 't_gateio_contract_info'
    query = f'SELECT * FROM {table_name}'
    df2 = pd.read_sql(query, con=connection)
    df2['inst_id'] = df2['inst_id'].apply(lambda x: 'GATEIO.InstType_USDT_SWAP.' + x)
    df = pd.concat([df1, df2], axis=0)
    df.set_index('inst_id')
    df = df.set_index('inst_id')
    connection.close()
    return df


def get_bn_bb_funding_interval():
    connection = pymysql.connect(host='172.31.36.194', port=3306, user='root', password='Tr8EWXcvSjVwDeW%', db='rad_bp_se', charset='utf8')
    table_name = 't_binance_contract_info'
    query = f'SELECT * FROM {table_name}'
    df1 = pd.read_sql(query, con=connection)
    df1['inst_id'] = df1['inst_id'].apply(lambda x: 'BINANCE.InstType_USDT_SWAP.' + x)
    table_name = 't_bybit_contract_info'
    query = f'SELECT * FROM {table_name}'
    df2 = pd.read_sql(query, con=connection)
    df2['inst_id'] = df2['inst_id'].apply(lambda x: 'BYBIT.InstType_USDT_SWAP.' + x)
    df = pd.concat([df1, df2], axis=0)
    df = df.set_index('inst_id')
    connection.close()
    return df