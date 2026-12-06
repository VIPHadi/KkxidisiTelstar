# -*- coding: utf-8 -*-
"""شغّله مرة واحدة → يدخل رقمك + الكود → يطبع SESSION_STR"""
from telethon.sync import TelegramClient
from telethon.sessions import StringSession

API_ID, API_HASH = 0, ""      # حط قيمك من my.telegram.org

with TelegramClient(StringSession(), API_ID, API_HASH) as c:
    s = c.session.save()
    print("\n" + "=" * 50)
    print("SESSION_STR =")
    print(s)
    print("=" * 50)
