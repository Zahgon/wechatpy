# -*- coding: utf-8 -*-

from wechatpy.client.api.base import BaseWeChatAPI


class MerchantCategory(BaseWeChatAPI):

    API_BASE_URL = "https://api.weixin.qq.com/"

    def get_sub_categories(self, cate_id):
        pass

    def get_sku_list(self, cate_id):
        pass

    def get_properties(self, cate_id):
        pass
