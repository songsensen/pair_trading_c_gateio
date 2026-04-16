from datetime import datetime
import os
import sys
import requests


def read_stop_status(ctx):
    if not ctx.error_flag:
        utcnow = datetime.utcnow()
        mm = int(utcnow.strftime("%M"))
        if mm % 2 == 0:
            if ctx.last_read_time is None or (utcnow - ctx.last_read_time).total_seconds() > 60:
                ctx.last_read_time = utcnow
                ctx.logger.save_info('log_info', f'======= read stop status {utcnow.strftime("%Y-%m-%d %H:%M")}')
                if not os.path.exists(ctx.stop_switch_file):
                    ctx.logger.save_info('log_info', f'======= read stop status file not exists')
                else:
                    fin = open(ctx.stop_switch_file, 'r')
                    for line in fin.readlines():
                        data = line.split("=")
                        if len(data) == 2:
                            if data[0] == "stop":
                                ctx.logger.save_info('log_info', f'======= read stop status: {data[1]}')
                                if data[1].strip() == "True":
                                    ctx.stop_switch = True
                                    ctx.logger.save_info('log_info', f'===>>> {ctx.strategy_name} stop')
                                    # # 搞个线程播报 不能阻塞策略
                                    text = f"【Info】【{ctx.strategy_name}】【{datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')}】\n"
                                    text = text + f"on_timer\n"
                                    text = text + f"Stopping {ctx.strategy_name}\n"
                                    # 飞书通知
                                    msg = {"msg_type": "text",
                                           "content": {
                                               "text": text
                                           }
                                           }
                                    response = requests.post(ctx.boturl, timeout=5, headers={"Content-Type": "application/json"}, json=msg)
                    fin.close()
    if ctx.stop_switch:
        if len(ctx.algo_od_mgr.strategy_order_id) == 0:
            ctx.run_switch = False
            ctx.logger.save_info('log_info', 'run_switch==False')


def init_stop_file(strategy_name):
    stop_file = open(f"./stop_switch/{strategy_name}_stop_switch.info", "w")
    stop_file.write("stop=False")
    stop_file.close()
