#-*- coding:utf-8 -*-
'''
supertopic.py test version
'''

from selenium import webdriver
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from pyvirtualdisplay import Display
import sys
import time
import datetime
import os
import random

# 大搬运根
dabanyun_root = '/opt/dabanyun'
# 浏览器的user-data-dir
user_data = '{}/cc/'.format(dabanyun_root)

now = datetime.datetime.now()

def main(period):
    # xvnc虚拟桌面启动
    display = Display(backend="xvnc",rfbport=5901, size=(1920, 1080))
    display.start()

    option = webdriver.ChromeOptions()
    option.add_argument('--no-sandbox')
    option.add_argument('user-data-dir=%s' % user_data)
    driver = webdriver.Chrome(options=option)

    # 指定文案和配图的子目录
    copywriting_dir = '{}/data/{}/copywriting/'.format(dabanyun_root,period)
    jpg_dir = '{}/data/{}/jpg/'.format(dabanyun_root,period)
    copywriting_files = os.listdir(copywriting_dir)
    jpg_files = os.listdir(jpg_dir)

   # 随机指定一个文案和配图的文件
    copywriting_file = "%s%s" % (copywriting_dir, copywriting_files[random.randint(
                            1, len(copywriting_files))-1])
    
    jpg_file = "%s%s" % (jpg_dir, jpg_files[random.randint(
                    1, len(jpg_files))-1])

    # 打开文件文件，拿到一个文案存变量copywriting
    fp = open(copywriting_file, 'r')
    copywriting = fp.read()
    fp.close()
    
    # 合成微博文案
    if period == 'morning':
        weibo_copywriting = u'#早安[超话]# %s' % (copywriting) 
        supertopic_url = u'https://weibo.com/p/10080891f4af4c94d8f5ff5094d0c8f5ec645d'
    if period == 'afternoon':
        weibo_copywriting = u'%s \n%s年%s月%s日%s:00分' % (
                                copywriting, now.year, now.month, now.day, now.hour)
        supertopic_url = u'https://weibo.com/p/100808d3a2ca3dab11e10258174fda92f34806'
    if period == 'night':
        weibo_copywriting = u'#晚安[超话]# %s \n%s年%s月%s日,晚安！' % (
                                copywriting, now.year, now.month, now.day)
        supertopic_url = u'https://weibo.com/p/1008085b9bd653dad689c166baee203ca8e979'
    if period == 'eachother':
        weibo_copywriting = u'#互粉[超话]# 诚信互粉，有关必回[手指比心][期待]\n\%s\n%s年%s月%s日' % (
                                copywriting, now.year, now.month, now.day) 
        supertopic_url = u'https://weibo.com/p/10080896b3c9baab600f412e89cc52a63521ee'

    # =======================================================================
    driver.get(supertopic_url)
    driver.implicitly_wait(5)

    # 填写文案
    xpath = "//*[@id='Pl_Core_PublishV6__259']/div/div/div/div/div[2]/div[2]/div[1]/textarea"
    driver.find_element(By.XPATH,xpath).click()
    time.sleep(2)
    driver.find_element(By.XPATH,xpath).send_keys(weibo_copywriting)
    
    # 填入配图
    xpath = "//*[@id='Pl_Core_PublishV6__259']/div/div/div/div/div[2]/div[2]/div[2]/div[2]/a[2]"
    driver.find_element(By.XPATH,xpath).click()
    xpath = "//*[@id='homeWrap']/div[1]/div/div[4]/div/div[1]/div/div[2]/div/span/div"
    time.sleep(2)

    # 单图/多图
    # 这个地方的xpath要用full xpath，不能用”//*[@id=...."的格式，id每次都会变动
    xpath = "/html/body/div[1]/div/div[2]/div/div[2]/div[1]/div[3]/div/div/div/div/div[2]/div[2]/div[2]{}"
    for i in range(1, 10):
        if i == 1:
            fullpath = xpath.format('/div[3]/div/div[2]/div/ul/li[1]')
        else:
            fullpath = xpath.format('/div[4]/div/div[2]/div/div[2]/div[1]/div/ul/li[{}]'.format(i))
        driver.find_element(By.XPATH,fullpath).click()
        time.sleep(2)
        xdotool_cmd = 'xdotool type {}/{}.png'.format(jpg_file, i)
        os.system(xdotool_cmd)
        time.sleep(2)
        os.system('xdotool key Return')
        time.sleep(2)
    time.sleep(5)

    # 发送
    xpath = "//*[@id='Pl_Core_PublishV6__259']/div/div/div/div/div[2]/div[2]/div[2]/div[1]/a"
    driver.find_element(By.XPATH, xpath).click()
    time.sleep(2) 

    # ============== 关闭浏览器 ==============
    driver.close()
    driver.quit()
    display.stop()

if __name__ == "__main__":
    main(sys.argv[1])
