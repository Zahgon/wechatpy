# -*- coding: utf-8 -*-
import hashlib
import json

from wechatpy.pay.v3.api.base import BaseWeChatPayAPI


class WeChatMedia(BaseWeChatPayAPI):
    def upload_image(self, file_bytes, filename, mimetype="image/jpg"):
        """
        上传图片

        :param file_bytes: 上传的文件二进制
        :param filename: 文件名
        :param mimetype: 文件mime type
        :return: 返回的结果数据
        """
        pass
