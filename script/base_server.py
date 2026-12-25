"""
基础服务类：创建dubboclient实例
"""
from dubboclient import DubboClient


class BaseServer(object):
    def __init__(self):
        self.dubbo_client = DubboClient("YOUR_DUBBO_HOST", 6502)

