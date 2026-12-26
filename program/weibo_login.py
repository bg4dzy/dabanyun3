#-*_ coding:utf-8 -*-
'''
大搬运 v1.0.1 配套程序:登录微博获得本地user data
@Author : Zhu Yun
@Email: 54908080@qq.com
@createtime : 2022/1/18
'''

from selenium import webdriver
from pyvirtualdisplay import Display

dabanyun_root = '/opt/dabanyun/%s'
#user_data = dabanyun_root % 'cc/'
user_data = '/opt/cc/'

disp = Display(backend="xvnc", rfbport=5900,size=(1440,900))
disp.start()

print("xvnc already started, and press any key to contiune...")
input()

option = webdriver.ChromeOptions()
option.add_argument('--no-sandbox')
option.add_argument('user-data-dir=%s' % user_data)

driver = webdriver.Chrome(options=option)

driver.get('https://weibo.com/')

print("Login Sina Weibo, and press any key to contiune...")
input()

driver.close()
disp.stop()
