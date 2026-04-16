import requests

def get_gateio_funding_time():
    m_funding_time = {}
    host = "https://api.gateio.ws"
    prefix = "/api/v4"
    headers = {'Accept': 'application/json', 'Content-Type': 'application/json'}
    url = '/futures/usdt/contracts'
    try:
        r = requests.request('GET', host + prefix + url, headers=headers)
        contracts = r.json()
        for contract in contracts:
            symbol = contract['name']
            symbol = symbol.replace('_', '-')
            key = "GATEIO.InstType_USDT_SWAP." + symbol
            funding_time = int(contract['funding_next_apply']) * 1000 * 1000
            funding_interval = contract['funding_interval']
            m_funding_time[key] = funding_time
    except Exception as e:
        print(e)
    return m_funding_time