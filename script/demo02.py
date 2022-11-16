"""
1. 导包 from dubboclient import DubboClient
2. 创建 DubboClient类实例，指定 IP 和 port (int类型)
3. 使用 实例调用 invoke() 方法。 传入：服务名、方法名、实参(方法使用)。获取响应结果
4. 打印响应结果
"""
# 根据日期修改预约设置数量
from dubboclient import DubboClient

dubbclt = DubboClient("211.103.136.244", 6502)
# class表示自定义包调用，自定义包名调用时 传入参数必须为字典形式
data = {"orderDate": "2022-11-13 16:33:13", "number": 110, "class": "com.itheima.pojo.OrderSetting"}
res = dubbclt.invoke("OrderSettingService", "editNumberByDate", data)
print(res)
