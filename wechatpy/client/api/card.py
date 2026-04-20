# -*- coding: utf-8 -*-
from operator import itemgetter


from wechatpy.client.api.base import BaseWeChatAPI


class WeChatCard(BaseWeChatAPI):

    API_BASE_URL = "https://api.weixin.qq.com/"

    def create(self, card_data):
        """
        创建卡券

        详情请参考
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Create_a_Coupon_Voucher_or_Card.html#8

        :param card_data: 卡券信息
        :return: 创建的卡券 ID
        """
        result = self._post("card/create", data=card_data, result_processor=itemgetter("card_id"))
        return result

    def batch_add_locations(self, location_data):
        """
        ⚠️已废弃
        批量导入门店信息

        :param location_data: 门店信息
        :return: 门店 ID 列表，插入失败的门店元素值为 -1
        """
        pass

    def batch_get_locations(self, offset=0, count=0):
        """
        ⚠️已废弃
        批量获取门店信息
        """
        pass

    def get_colors(self):
        """
        获得卡券的最新颜色列表，用于创建卡券
        目前微信提供包括十四种色值供开发者使用。

        详情请参考
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Create_a_Coupon_Voucher_or_Card.html#7

        :return: 颜色列表
        """
        pass

    def create_qrcode(self, qrcode_data):
        """
        创建卡券二维码

        详情请参考
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Distributing_Coupons_Vouchers_and_Cards.html#0

        :param qrcode_data: 二维码信息
        :return: 二维码 ticket，可使用 :func:show_qrcode 换取二维码文件
        """
        pass

    def create_landingpage(self, buffer_data):
        """
        创建货架

        详情请参考
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Distributing_Coupons_Vouchers_and_Cards.html#3

        """
        pass

    def get_html(self, card_id):
        """
        图文消息群发卡券

        详情请参考
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Distributing_Coupons_Vouchers_and_Cards.html#6
        """
        pass

    def consume_code(self, code, card_id=None):
        """
        消耗 code

        详情请参考
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Redeeming_a_coupon_voucher_or_card.html#0
        """
        pass

    def decrypt_code(self, encrypt_code):
        """
        解码加密的 code

        详情请参考
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Redeeming_a_coupon_voucher_or_card.html#0
        """
        pass

    def delete(self, card_id):
        """
        删除卡券

        详情请参考
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Managing_Coupons_Vouchers_and_Cards.html#7
        """
        return self._post("card/delete", data={"card_id": card_id})

    def get_code(self, code, card_id=None, check_consume=True):
        """
        查询 code 信息

        详情请参考
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Managing_Coupons_Vouchers_and_Cards.html#0
        """
        pass

    def get_card_list(self, openid, card_id=None):
        """
        用于获取用户卡包里的，属于该appid下的卡券。

        详情请参考
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Managing_Coupons_Vouchers_and_Cards.html#1
        """
        pass

    def batch_get(self, offset=0, count=50, status_list=None):
        """
        批量查询卡券信息

        详情请参考
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Managing_Coupons_Vouchers_and_Cards.html#3

        :param offset: 查询卡列表的起始偏移量，从0开始，即offset: 5是指从从列表里的第六个开始读取。
        :param count: 需要查询的卡片的数量（数量最大50）
        :param status_list: 支持开发者拉出指定状态的卡券列表
        """
        pass

    def get(self, card_id):
        """
        查询卡券详情

        详情请参考
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Managing_Coupons_Vouchers_and_Cards.html#2
        """
        result = self._post("card/get", data={"card_id": card_id}, result_processor=itemgetter("card"))
        return result

    def update_code(self, card_id, old_code, new_code):
        """
        更新卡券 code

        详情请参考
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Managing_Coupons_Vouchers_and_Cards.html#6

        :param card_id: 卡券ID。自定义 Code 码卡券为必填
        :param old_code: 需变更的 Code 码
        :param new_code: 变更后的有效 Code 码
        """
        pass

    def invalid_code(self, code, card_id=None):
        """
        设置卡券失效

        详情请参考
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Managing_Coupons_Vouchers_and_Cards.html#8
        """
        pass

    def update(self, card_data):
        """
        更新卡券信息

        详情请参考
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Managing_Coupons_Vouchers_and_Cards.html#4
        """
        return self._post("card/update", data=card_data)

    def set_paycell(self, card_id, is_open):
        """
        设置买单接口

        详情请参考
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Create_a_Coupon_Voucher_or_Card.html#12
        """
        pass

    def set_test_whitelist(self, openids=None, usernames=None):
        """
        设置卡券测试用户白名单

        详情请参考
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Distributing_Coupons_Vouchers_and_Cards.html#12
        """
        pass

    def activate_membercard(self, membership_number, code, **kwargs):
        """
        激活会员卡 - 接口激活方式

        详情请参见
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Membership_Cards/Create_a_membership_card.html#14

        参数示例：
        {
            "init_bonus": 100,
            "init_bonus_record":"旧积分同步",
            "init_balance": 200,
            "membership_number": "AAA00000001",
            "code": "12312313",
            "card_id": "xxxx_card_id",
            "background_pic_url": "https://mmbiz.qlogo.cn/mmbiz/0?wx_fmt=jpeg",
            "init_custom_field_value1": "xxxxx",
            "init_custom_field_value2": "xxxxx",
            "init_custom_field_value3": "xxxxx"
        }

        返回示例：
        {"errcode":0,   "errmsg":"ok"}

        :param membership_number: 必填，会员卡编号，由开发者填入，作为序列号显示在用户的卡包里。可与Code码保持等值
        :param code: 必填，领取会员卡用户获得的code
        :return: 参见返回示例
        """
        pass

    def update_membercard(self, code, card_id, **kwargs):
        """
        更新会员信息

        详情请参见
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Membership_Cards/Create_a_membership_card.html#18

        注意事项：
        1.开发者可以同时传入add_bonus和bonus解决由于同步失败带来的幂等性问题。同时传入add_bonus和bonus时
            add_bonus作为积分变动消息中的变量值，而bonus作为卡面上的总积分额度显示。余额变动同理。
        2.开发者可以传入is_notify_bonus控制特殊的积分对账变动不发送消息，余额变动同理。

        参数示例：
        {
            "code": "179011264953",
            "card_id": "p1Pj9jr90_SQRaVqYI239Ka1erkI",
            "background_pic_url": "https://mmbiz.qlogo.cn/mmbiz/0?wx_fmt=jpeg",
            "record_bonus": "消费30元，获得3积分",
            "bonus": 3000,
            "add_bonus": 30,
            "balance": 3000,
            "add_balance": -30,
            "record_balance": "购买焦糖玛琪朵一杯，扣除金额30元。",
            "custom_field_value1": "xxxxx"，
            "custom_field_value2": "xxxxx"，
            "notify_optional": {
                "is_notify_bonus": true,
                "is_notify_balance": true,
                "is_notify_custom_field1":true
            }
        }

        返回示例：
        {
            "errcode": 0,
            "errmsg": "ok",
            "result_bonus": 100,
            "result_balance": 200,
            "openid": "oFS7Fjl0WsZ9AMZqrI80nbIq8xrA"
        }

        :param code: 必填，卡券Code码
        :param card_id: 必填，卡券ID
        :param kwargs: 其他非必填字段，包含则更新对应字段。详情参见微信文档 “7 更新会员信息” 部分
        :return: 参见返回示例
        """
        pass

    def get_membercard_user_info(self, card_id, code):
        """
        查询会员卡的会员信息

        详情请参见
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Membership_Cards/Create_a_membership_card.html#16

        :param card_id: 查询会员卡的 Card ID
        :param code: 所查询用户领取到的 code 值
        :return: 会员信息，包括激活资料、积分信息以及余额等信息
        """
        pass

    def add_pay_giftcard(self, base_info, extra_info, is_membercard):
        """
        新增支付后投放卡券的规则，支持支付后领卡，支付后赠券

        详情请参见
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Membership_Cards/Manage_Member_Card.html#4

        :param base_info: 营销规则结构体
        :type base_info: dict
        :param extra_info: 支付规则结构体
        :type extra_info: dict
        :param is_membercard: 本次规则是否是领卡。（领卡传入 True, 赠券传入 False）
        :type is_membercard: bool
        :return: 规则 ID, 设置成功的列表，以及设置失败的列表
        """
        pass

    def del_pay_giftcard(self, rule_id):
        """
        删除支付后投放卡券的规则

        详情请参见
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Membership_Cards/Manage_Member_Card.html#4

        :param rule_id: 支付即会员的规则 ID
        """
        pass

    def get_pay_giftcard(self, rule_id):
        """
        查询支付后投放卡券的规则

        详情请参见
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Membership_Cards/Manage_Member_Card.html#4

        :param rule_id: 支付即会员的规则 ID
        :return: 支付后投放卡券的规则
        :rtype: dict
        """
        pass

    def batch_get_pay_giftcard(self, effective=True, offset=0, count=10):
        """
        批量查询支付后投放卡券的规则

        详情请参见
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Membership_Cards/Manage_Member_Card.html#4

        :param effective: 是否仅查询生效的规则
        :type effective: bool
        :param offset: 起始偏移量
        :type offset: int
        :param count: 查询的数量
        :type count: int
        :return: 支付后投放卡券规则的总数，以及查询到的列表
        """
        pass

    def update_movie_ticket(
        self,
        code,
        ticket_class,
        show_time,
        duration,
        screening_room,
        seat_number,
        card_id=None,
    ):
        """
        更新电影票

        详情请参考
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Special_ticket.html#7
        """
        pass

    def checkin_boardingpass(
        self,
        code,
        passenger_name,
        seat_class,
        etkt_bnr,
        seat="",
        gate="",
        boarding_time=None,
        is_cancel=False,
        qrcode_data=None,
        card_id=None,
    ):
        """
        飞机票接口

        详情请参考
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Special_ticket.html#3
        """
        pass

    def update_luckymoney_balance(self, code, balance, card_id=None):
        """
        ⚠️已废弃
        更新红包余额
        """
        pass

    def get_redirect_url(self, url, encrypt_code, card_id):
        """
        获取卡券跳转外链
        """
        pass

    def deposit_code(self, card_id, codes):
        """
        导入code
        """
        pass

    def get_deposit_count(self, card_id):
        """
        查询导入code数目
        """
        pass

    def check_code(self, card_id, codes):
        """
        核查code
        """
        pass

    def modify_stock(self, card_id, n):
        """
        修改库存
        """
        pass

    def get_activate_url(self, card_id, outer_str=None):
        """
        获取开卡插件 Url, 内含调用开卡插件所需的参数
        详情请参考
        https://mp.weixin.qq.com/wiki?id=mp1499332673_Unm7V

        :param card_id: 会员卡的card_id
        :param outer_str: 渠道值，用于统计本次领取的渠道参数
        :return: 内含调用开卡插件所需的参数的 Url
        """
        pass

    def get_activate_info(self, activate_ticket):
        """
        获取用户开卡时提交的信息

        详情请参考
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Membership_Cards/Create_a_membership_card.html#16

        :param activate_ticket: 跳转型开卡组件开卡后回调中的激活票据，可以用来获取用户开卡资料
        :return: 用户开卡时填写的字段值
        """
        pass

    def set_activate_user_form(self, card_id, **kwargs):
        """
        设置开卡字段接口

        详情请参考
        https://developers.weixin.qq.com/doc/offiaccount/Cards_and_Offer/Membership_Cards/Create_a_membership_card.html#16

        "6 激活会员卡" -> "6.2 一键激活" -> "步骤二：设置开卡字段接口"

        参数示例：
        {
            "card_id": "pbLatjnrwUUdZI641gKdTMJzHGfc",
            "service_statement": {
                "name": "会员守则",
                "url": "https://www.qq.com"
            },
            "bind_old_card": {
                "name": "老会员绑定",
                "url": "https://www.qq.com"
            },
            "required_form": {
                "can_modify"：false,
                "rich_field_list": [
                    {
                        "type": "FORM_FIELD_RADIO",
                        "name": "兴趣",
                        "values": [
                            "钢琴",
                            "舞蹈",
                            "足球"
                        ]
                    },
                    {
                        "type": "FORM_FIELD_SELECT",
                        "name": "喜好",
                        "values": [
                            "郭敬明",
                            "韩寒",
                            "南派三叔"
                        ]
                    },
                    {
                        "type": "FORM_FIELD_CHECK_BOX",
                        "name": "职业",
                        "values": [
                            "赛车手",
                            "旅行家"
                        ]
                    }
                ],
                "common_field_id_list": [
                    "USER_FORM_INFO_FLAG_MOBILE"
                ]
            },
            "optional_form": {
                "can_modify"：false,
                "common_field_id_list": [
                    "USER_FORM_INFO_FLAG_LOCATION",
                    "USER_FORM_INFO_FLAG_BIRTHDAY"
                ],
                "custom_field_list": [
                    "喜欢的电影"
                ]
            }
        }
        common_field_id_list 值见常量 `wechatpy.constants.UserFormInfoFlag`

        :param card_id: 卡券ID
        :param kwargs: 其他非必填参数，见微信文档
        """
        pass
