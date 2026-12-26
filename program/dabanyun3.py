#-*- coding:utf-8 -*-
'''
    大搬运3.0

    初始化虚拟桌面
    启动浏览器，载入用户cookie
    把selenium和xdotool的常用动作封装起来
'''
from pyvirtualdisplay import Display
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import TimeoutException
import time 
import os

class Dabanyun():
    
    # 模拟鼠标操作、等待浏览器对javascript的响应、xdotool键盘的输入…………
    sim_delay = 2 

    def __init__(self):
        self.display = Display(backend="xvnc",rfbport=5900, size=(1440,900))
        self.display.start()
        self.option = webdriver.ChromeOptions()
        self.option.add_argument('--no-sandbox')
        self.option.add_argument('user-data-dir=/opt/cc')
        self.driver = webdriver.Chrome(options = self.option)

    def __del__(self):
        self.driver.close()
        self.driver.quit()
        self.display.stop()

    def open(self, url,tag="textarea"):
        '''
        加载url
        通过页面的TAG标签是否加载完成，判断此页面是否加载完毕
        等待10秒，如果没有完成，则抛出一个错误，说明网络有问题
        '''
        try:
            self.driver.get(url)
            wait = WebDriverWait(self.driver, 10)
            wait.until(EC.presence_of_element_located((By.TAG_NAME, tag)))
            return True, "load complete"
        except TimeoutException:
            return False,"[open]: element not found in 10 seconds, maybe network connection problem"

    def click(self, xpath):
        '''
        定位到xpath，然后click
       '''
        try:
            self.driver.find_element(By.XPATH, xpath).click()
            time.sleep(self.sim_delay)
            return True, "click ok"
        except NoSuchElementException:
            return False, "[click]: element not exist"

    def typein(self, xpath, text):
        '''
        定位到xpath,然后输入text
        '''
        try:
            self.driver.find_element(By.XPATH, xpath).send_keys(text)
            # 需要等2秒，模拟鼠标操作，等待浏览器对javascript的相应，同click(self, xpath)
            time.sleep(self.sim_delay)
            return True, "send text ok"
        except NoSuchElementException:
            return False, "[typein]: element not exist"

    def dialog_typein(self, TYPE, value):
        '''
        对话框操作，两种动作
        其一为type，键入文字，一般用户输入文件标识符；
        其二为key，键盘上的功能按键，如回车Return(不是Enter)
        '''
        xdotool_cmd = 'xdotool {} {}'.format(TYPE, value)
        os.system(xdotool_cmd)
        time.sleep(self.sim_delay)

if __name__ == "__main__":
    browser = Dabanyun()

    stat = browser.open("https://www.baidu.com")
    print(stat)

    input("press any to end.")
