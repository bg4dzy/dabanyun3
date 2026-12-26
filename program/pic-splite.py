# -*- coding: utf-8 -*-
'''
大搬运 v1.0 配套程序:1080x1080的图片分裂成9张360x360图片，用于发9宫格
@Email: 54908080@qq.com
@createtime : 2021/12/15

用法：
放于jpg目录下运行
ls *.jpg | xargs -n 1 bash -c 'python3 pic-splite.py "$0"' 

参考：
ls -1 *.png | xargs -n 1 bash -c 'convert "$0" "${0%.png}.jpg"'

'''

from PIL import Image
import sys
import os


#filename = r'/home/zhuyun/t/goodmoring-1.jpg'
filename = sys.argv[1]
img = Image.open(filename)
size = img.size

weight = int(size[0] // 3)
height = int(size[1] // 3)

print("Processing %s..." % filename)
os.system("mkdir {}".format(filename[:-4]))
os.system("cd {}".format(filename[:-4]))

filecount = 1
for j in range(3):
    for i in range(3):
        box = (weight * i, height * j, weight * (i + 1), height * (j + 1))
        region = img.crop(box)
        region.save('{}.png'.format(filecount))
        filecount = filecount + 1
        
for i in range(9):
	os.system("mv {}.png {}".format(i+1,filename[:-4]))
