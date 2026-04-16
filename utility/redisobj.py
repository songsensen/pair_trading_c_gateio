import sys
import traceback

VERSION = ''
with open('/inc/version.inc') as f:
    lines = f.readlines()
    VERSION = lines[0].split('=')[1].strip()
sys.path.append('/opt/version/' + VERSION)
sys.path.append('/opt/version/' + VERSION + '/python-libs')
import asyncio
import asyncio_redis
from redis import StrictRedis
import rapidjson
import time
import json
import yyjson


class REDISOBJ:
    def __init__(self, ip="127.0.0.1", port=9379, passwd=None):  # , passwd="hello", logger=None
        self.ip = ip
        self.port = port
        self.passwd = passwd
        if passwd:
            self.__conn = StrictRedis(host=self.ip, port=self.port, password=passwd, decode_responses=True)
        else:
            self.__conn = StrictRedis(host=self.ip, port=self.port, decode_responses=True)

    def sendcommand(self, pubchannel, command=None):
        if command:
            cmd = json.dumps(command)
            # cmd = str(command)
            # print(cmd, self.__conn.publish(pubchannel, cmd))
            print('sendcommand:')
            print(cmd, self.__conn.publish(pubchannel, cmd))

    async def subscribe_Msg(self, subchannels, OnMessageData=None):
        # Create connection
        connection = await asyncio_redis.Connection.create(host=self.ip, port=self.port, password=self.passwd)
        # Create subscriber.
        subscriber = await connection.start_subscribe()
        # Subscribe to channel.
        newChannels = []
        for channel in subchannels:
            newChannels.append(channel)
        await subscriber.subscribe(newChannels)
        # Inside a while loop, wait for incoming events.
        while True:
            try:
                reply = await subscriber.next_published()
                if OnMessageData:
                    # md = yyjson.loads(reply.value)
                    OnMessageData(reply.channel, reply.value)
            except Exception as e:
                print(traceback.format_exc())
                # print(e)
                # print(sys._getframe().f_code.co_filename)  # 当前文件名，可以通过__file__获得
                # print(sys._getframe().f_code.co_name)  # 当前函数名
                # print(sys._getframe().f_lineno)  # 当前行号

        # When finished, close the connection.
        # connection.close()