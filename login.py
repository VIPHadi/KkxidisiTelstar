# -*- coding: utf-8 -*-
"""شغّله مرة واحدة → يدخل رقمك + الكود → يطبع SESSION_STR"""
from telethon.sync import TelegramClient
from telethon.sessions import StringSession

API_ID   = 2040
API_HASH = "b18441a1ff607e10a989891a5462e627"

DEVICE = dict(
    device_model="Desktop",
    system_version="Windows 10",
    app_version="3.4.3 x64",
    lang_code="en",
    system_lang_code="en-US",
)

with TelegramClient(StringSession(), API_ID, API_HASH, **DEVICE) as c:
    s = c.session.save()
    print("\n" + "=" * 60)
    print("SESSION_STR =")
    print(s)
    print("=" * 60)
