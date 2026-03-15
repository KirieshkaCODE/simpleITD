# simpleITD

Python-библиотека для работы с API itd.com

## Установка
```bash
pip install git+https://github.com/KirieshkaCODE/simpleITD.git
```

Использование

```python
from simpleitd import ITDClient
client = ITDClient(cookies_str="sessionid=...")
me = client.get_me()
print(me)
```

Методы

· get_me()
· get_user_profile(username)
· get_posts_by_hashtag(hashtag, limit=20)
· like_post(post_id)
· comment_post(post_id, text)

Автор: KirieshkaCODE
