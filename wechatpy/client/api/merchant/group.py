# -*- coding: utf-8 -*-

from wechatpy.client.api.base import BaseWeChatAPI


class MerchantGroup(BaseWeChatAPI):

    API_BASE_URL = "https://api.weixin.qq.com/"

    def add(self, name, product_list):
        pass

    def delete(self, group_id):
        return self._post("merchant/group/del", data={"group_id": group_id})

    def update(self, group_id, name):
        return self._post(
            "merchant/group/propertymod",
            data={"group_id": group_id, "group_name": name},
        )

    def update_product(self, group_id, product):
        pass

    def get_all(self):
        pass

    def get(self, group_id):
        res = self._post(
            "merchant/group/getbyid",
            data={"group_id": group_id},
            result_processor=lambda x: x["group_detail"],
        )
        return res
