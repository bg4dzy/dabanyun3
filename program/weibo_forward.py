#-*_ coding:utf-8 -*-
'''
大搬运 2.1.0
@Author : Zhu Yun
@Email: 54908080@qq.com
@createtime : 2022/2/7
@modify: 1.1.1 -> 2022/5/4
         1.1.2 -> 2022/5/5
         1.1.3 -> 2022/5/30
         2.0.1 -> 2023/6/22
         2.0.2 -> 2023/6/24
         2.1.0 -> 2025/8/10 转发AI评论
'''

from selenium import webdriver
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from pyvirtualdisplay import Display
from selenium.webdriver import ActionChains
from selenium.webdriver.common.keys import Keys
import sys
import os
import random
import time
import askAI

# 大搬运根
dabanyun_root = '/opt/dabanyun'
# 浏览器的user-data-dir
#user_data = '{}/cc/'.format(dabanyun_root)
user_data = '/opt/cc/'

# 是否启用AI
useAI = True 
# 是否输出调试信息
debug = True

########################################################################
# 转发微博，固定文案内容“转扩~” 2023/2/19
# 发布时间在_系统crontab和主函数main_中调度

def forward_weibo(d,url):
	# open url
	d.get(url)
	d.implicitly_wait(5)
	action = ActionChains(d)
		
	# 2.0.2
	i = 1
	while True:
		xpath = "//*[@id='scroller']/div[1]/div[{}]/div/article/div[1]/div/div[1]".format(i)
		element = d.find_element(By.XPATH, xpath)
		if debug:
			print(u'[获得原始文案]:{}'.format(element.text))
		if len(element.text) != 0:
			break
		i += 1
		action.send_keys(Keys.PAGE_DOWN).perform()
				
	# click 转发组
	xpath = "//*[@id='scroller']/div[1]/div[{}]/div/article/footer/div/div/div/div[1]/div/div/span".format(i)
	d.find_element(By.XPATH,xpath).click()
	time.sleep(5)
    	
	# click 转发
	#xpath = "//*[@id='scroller']/div[1]/div[{}]/div/article/footer/div/div/div/div[1]/div/div/div/div/div[2]".format(i)
	#d.find_element(By.XPATH,xpath).click()
	#time.sleep(5)
	
	# 1.抓取话题
	xpath = "//*[@id='scroller']/div[1]/div[{}]/div/article/div[1]/div/div[1]".format(i)
	topic = ""
	if len(d.find_element(By.XPATH,xpath).text.split(u"#")) > 1 :
		topic = d.find_element(By.XPATH,xpath).text.split(u"#")[1]
	if debug:
		print(u'[抓取话题]:{}'.format(topic))
	# 2-1.启用AI，调用askAI提问，并获得回答
	if useAI:
		copywriting = u'#{}# {}'.format(topic,askAI.askAI(u'评论话题{},字数在100字左右'.format(topic)))
	# 2-2.关闭AI，就 转扩~~
	else:
		copywriting = u'#{}# [话筒]转扩~~'.format(topic)
	
	if debug:
		print(u'[转发文案]:{}'.format(copywriting))
		
	xpath = "//*[@id='scroller']/div[1]/div[{}]/div/article/div[2]/div[2]/div[1]/div[2]/div/div[1]/div/textarea".format(i)
	d.find_element(By.XPATH,xpath).click()
	time.sleep(3)
	d.find_element(By.XPATH,xpath).send_keys(copywriting)
	time.sleep(5)
	
	# click 转发
	xpath = "//*[@id='scroller']/div[1]/div[{}]/div/article/div[2]/div[2]/div[1]/div[2]/div/div[3]/div/button".format(i)
	d.find_element(By.XPATH,xpath).click()
	time.sleep(5)
	
########################################################################

########################################################################
# 主程序 2023/6/22
# 启动虚拟桌面和ChromeDriver
if __name__ == "__main__":
	# Xvnc虚拟桌面启动
	display = Display(backend="xvnc",rfbport=5900,size=(1440,900))
	display.start()
	
	# 启动浏览器
	option = webdriver.ChromeOptions()
	option.add_argument('--no-sandbox')
	option.add_argument('user-data-dir=%s' % user_data)
	driver = webdriver.Chrome(options=option)
	
	# 调用转发
	#try:
	forward_weibo(driver,"https://weibo.com/{}".format(sys.argv[1]))
	#except NoSuchElementException:
	#	print('No Such ElementException')
	
	# 关闭浏览器和Xvnc
	driver.close()
	driver.quit()
	display.stop()
