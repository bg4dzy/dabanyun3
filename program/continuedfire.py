#-*- coding:utf-8 -*-
'''
    微博续火

    通过crontab调度，自动向用户列表发送消息，
    实现每日发送消息
'''

import dabanyun3
import json
import datetime 
import random

# 打开续火的用户列表
userlist_file = "/opt/dabanyun/program/userlist.json"
with open(file = userlist_file, mode = "r") as ulf:
    userlist = json.load(ulf)

# 打开文案的列表
cw_file = "/opt/dabanyun/program/goodmorning.json"
with open(file = cw_file, mode = "r") as cwf:
    cws = json.load(cwf)

# 打开浏览器和相关页面
browser = dabanyun3.Dabanyun()
stat = browser.open("https://api.weibo.com/chat#/chat", "input")

for user in userlist:
    # 确保网页加载后操作
    if stat[0]:
        # 查找联系人的输入框
        r = browser.typein("//*[@id='app']/div/div/div[1]/div[2]/div/input[1]", user["user"])
        print(">>", r)
        # 输入用户关键字后，匹配的第一个用户，click以下，就会出现右边的对话记录
        r = browser.click("//*[@id='app']/div/div/div[1]/div[3]/div/div[1]/div/div/ul/li/div[1]/div/img")
        print(">>", r)
        if r[0]:
            # 输入问候语，然后“回车”发送
            browser.typein("//*[@id='webchat-textarea']", cws[random.randint(1, len(cws) - 1)]["copywriting"] + dabanyun3.Keys.ENTER)
        else:
            # 如果没有匹配第一个，会在输入框右侧出现一个叉，click
            # 避免无法找到的用户导致无法清除框内容，影响下一个
            browser.click("//*[@id='app']/div/div/div[1]/div[2]/div/div")
