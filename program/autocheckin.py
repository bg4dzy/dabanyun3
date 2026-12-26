#-*- coding:utf-8 -*-
'''
    微博超话自动签到

    通过crontab调度，自动完成超话列表的签到
'''

import dabanyun3
import json

list_file = "/opt/dabanyun/program/supertopic_list.json"
with open(file = list_file, mode = "r") as lf:  # lf: list file
    spl = json.load(lf)                         #spl: super topic list

browser = dabanyun3.Dabanyun()

for sp in spl:
    print(sp["name"])
    stat = browser.open(sp["url"])
    if stat[0]:
        browser.click(" //*[@id='Pl_Core_StuffHeader__1']/div/div[2]/div/div[3]/div/div[3]/a/span")
    
