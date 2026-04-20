# -*- coding: utf-8 -*-


import time

from wechatpy.client.api.base import BaseWeChatAPI
from wechatpy.utils import WeChatSigner


class WeChatJSAPI(BaseWeChatAPI):
    """
    https://work.weixin.qq.com/api/doc#90001/90144/90539
    """

    def get_ticket(self):
        """
        获取企业的jsapi_ticket

        https://work.weixin.qq.com/api/doc#90001/90144/90539/获取企业的jsapi_ticket/

        :return: 返回的 JSON 数据包
        """
        pass

    def get_jsapi_signature(self, noncestr, ticket, timestamp, url):
        """
        获取 JSAPI 签名

        https://work.weixin.qq.com/api/doc#90001/90144/90539/签名算法/

        :param noncestr: nonce string
        :param ticket: JS-SDK ticket
        :param timestamp: 时间戳
        :param url: URL
        :return: 签名
        """
        pass

    def get_agent_ticket(self):
        """
        获取应用的jsapi_ticket

        https://work.weixin.qq.com/api/doc#90001/90144/90539/获取应用的jsapi_ticket/

        :return: 返回的 JSON 数据包
        """
        pass

    def get_jsapi_ticket(self):
        """
        获取微信 JS-SDK ticket

        该方法会通过 session 对象自动缓存管理 ticket

        :return: ticket
        """
        pass

    def get_agent_jsapi_ticket(self):
        """
        获取应用的jsapi_ticket

        该方法会通过 session 对象自动缓存管理 ticket

        :return: ticket
        """
        pass
