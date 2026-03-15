import requests
import logging
from urllib.parse import quote

logger = logging.getLogger(__name__)

class ITDClient:
    BASE_URL = "https://xn--d1ahd.com"

    def __init__(self, cookies_str=None, access_token=None, refresh_token=None):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64; rv:135.0) Gecko/20100101 Firefox/135.0',
            'Accept': 'application/json, text/plain, */*',
            'Accept-Language': 'ru-RU,ru;q=0.8,en-US;q=0.5,en;q=0.3',
            'Origin': self.BASE_URL,
            'Referer': self.BASE_URL + '/',
        })

        self.access_token = access_token
        self.refresh_token = refresh_token

        if cookies_str:
            self._load_cookies(cookies_str)
            self._refresh_token()

        if self.access_token:
            self.session.headers.update({'Authorization': f'Bearer {self.access_token}'})

    def _load_cookies(self, cookies_str):
        for item in cookies_str.split('; '):
            if '=' in item:
                key, val = item.split('=', 1)
                self.session.cookies.set(key, val, domain='xn--d1ahd.com')

    def _refresh_token(self):
        url = f"{self.BASE_URL}/api/v1/auth/refresh"
        try:
            resp = self.session.post(url, timeout=10)
            if resp.status_code == 200:
                data = resp.json()
                new_access = data.get('access_token') or data.get('token') or data.get('accessToken')
                new_refresh = data.get('refresh_token')
                if new_access:
                    self.access_token = new_access
                    self.session.headers.update({'Authorization': f'Bearer {self.access_token}'})
                if new_refresh:
                    self.refresh_token = new_refresh
                return True
        except Exception as e:
            logger.error(f"Refresh error: {e}")
        return False

    def _request(self, method, endpoint, **kwargs):
        url = self.BASE_URL + endpoint
        for attempt in range(2):
            resp = self.session.request(method, url, **kwargs)
            if resp.status_code == 401 and self.refresh_token and attempt == 0:
                logger.info("Token expired, refreshing...")
                if self._refresh_token():
                    continue
            return resp
        return resp

    def get_me(self):
        resp = self._request('GET', '/api/users/me')
        return resp.json() if resp.status_code == 200 else None

    def get_user_profile(self, username):
        endpoint = f"/api/users/{username}"
        resp = self._request('GET', endpoint)
        return resp.json() if resp.status_code == 200 else None

    def get_posts_by_hashtag(self, hashtag, limit=20):
        encoded = quote(hashtag.lstrip('#'))
        endpoint = f"/api/hashtags/{encoded}/posts"
        params = {'limit': limit}
        resp = self._request('GET', endpoint, params=params)
        if resp.status_code == 200:
            data = resp.json()
            if isinstance(data, dict):
                return data.get('data', {}).get('posts', [])
            return data
        return []

    def like_post(self, post_id):
        endpoint = f"/api/posts/{post_id}/like"
        resp = self._request('POST', endpoint, json={})
        return resp.status_code in (200, 201)

    def comment_post(self, post_id, text):
        endpoint = f"/api/posts/{post_id}/comments"
        resp = self._request('POST', endpoint, json={'content': text})
        return resp.status_code in (200, 201)

