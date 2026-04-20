# -*- coding: utf-8 -*-


class BaseWeChatAPI:
    """WeChat API base class"""

    def __init__(self, client=None):
        self._client = client

    def _get(self, url, **kwargs):
        if getattr(self, "API_BASE_URL", None):
            kwargs["api_base_url"] = self.API_BASE_URL
        return self._client.get(url, **kwargs)

    def _post(self, url, **kwargs):
        if getattr(self, "API_BASE_URL", None):
            kwargs["api_base_url"] = self.API_BASE_URL
        return self._client.post(url, **kwargs)

    @property
    def access_token(self):
        pass

    @property
    def session(self):
        pass

    @property
    def appid(self):
        pass

    @property
    def secret(self):
        pass
