import pyqrcode
 
# 设置二维码信息
s = "https://github.com/78/xiaozhi-esp32"
 
# 生成二维码
url = pyqrcode.create(s)
 
# 保存二维码
url.png("github.png", scale=8)
print("二维码已保存为 github.png")