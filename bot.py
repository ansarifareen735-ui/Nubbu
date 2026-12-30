import asyncio
import json
import os

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, InputMediaPhoto, Update
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, InputMediaPhoto, InputMediaVideo, Update
from telegram.error import TelegramError
from telegram.ext import (Application, CallbackQueryHandler, CommandHandler,
                          ContextTypes, MessageHandler, filters)

# ========== SETTINGS ==========
BOT_TOKEN = os.environ.get("BOT_TOKEN")
ADMIN_ID = 6942980345
GROUP_ID = -1005881297626
UPI_ID = "kingbano@fam"
PRICES = {
    "1": 75,
    "2": 45,
    "3": 55,
    "4": 35,
    "5": 40,
    "6": 55,
    "7": 35,
    "8": 35,
    "9": 120,
    "10": 119,
    "11": 250,
}
PROOF_LINK = "https://t.me/+41Y_RCQv4CVjYWI1"  # ya bot me /setproof https://t.me/yourchannel

PACKS = ["🔥 ᴄʜɪʟᴅ ᴘᴏᴍ • ₹75", "💎 ɢᴀʏʏ ᴍɪx •₹45", "👑 ɪɴꜱᴛᴀ ʟᴇᴀᴋ •₹55", "⭐ ᴜɴᴄʟᴇ ᴀɴᴛʏ •₹35",
         "🎁 ꜱɴᴀᴘᴄʜᴀᴛ ₹40", "🚀 ʀ@ᴘᴇ₹55", "💖 ᴅᴇꜱɪ ᴍᴀᴀʟ. ₹35", "🌟 ꜱʜᴜʙʜᴀꜱʜʀᴇᴇ •₹35",
         "🏆 ᴄᴘ+ᴍᴏᴍ ꜱᴏɴ •₹120", "⚡ ᴠɪᴘ-1₹119", "🎉 ᴀʟʟ ɪɴ ᴏɴᴇ •₹250"]
DELETE_AFTER = 20  # seconds

# ===== VIDEO KEYS =====
# Bot ko private me video bhejo, wo key dega. Yahan quotes me paste karo.
# Example:  "1": ["KEY_1", "KEY_2"],
VIDEOS = {
    "1": [
        "BAACAgUAAxkBAAMnazLVz9zpuKRastgOuLQTOar5b3kAApEmAAJiY0hVafLGphwvyik9BA",
        "BAACAgUAAxkBAAMoazLVz0YP8QcLiMrbvQaDJLrJtrMAApImAAJiY0hVGh61Xbjazhg9BA",
        "BAACAgUAAxkBAAMpazLVzz_7YFEIbfgITg1tVSYrTrsAApQmAAJiY0hVo_9U94TvNtw9BA",
        "BAACAgUAAxkBAAMqazLVz0lun-ZXKh6yMKoad-23bN8AAq8iAAIFZ4BVtDfROv6kw-89BA",
        "BAACAgUAAxkBAAMrazLVz1Nk4XsjEYp_Yy2LXurHh2cAArAiAAIFZ4BVY0N79Ruvv-w9BA",
        "BAACAgUAAxkBAAMsazLVzw0OlZB1wbO6W9Pob5X_-EEAAsQiAAIFZ4BVOBNuxUkhGWE9BA",
        "BAACAgUAAxkBAAMtazLVz58narv0gAXVh--zM2KCyGIAAsgiAAIFZ4BVewuAmaZYwKk9BA",
        "BAACAgUAAxkBAAMuazLVzwEAAYk8lfthllKwoazPT55NAALJIgACBWeAVRMmjzNKThamPQQ",
    ],
    "2": [
        "BAACAgUAAxkBAAM3azLWDIaU-Tm_jk3rM2KL8NwKuKkAAsYmAAJiY0hVtHI3hKuz9m89BA",
        "BAACAgUAAxkBAAM4azLWDNDYGAsIwxv5sT36k0_G3u4AAscmAAJiY0hVRwR4iLry6to9BA",
        "BAACAgUAAxkBAAM5azLWDAXBPNAP7qQahWSs98QOmfkAAsgmAAJiY0hV8fkzEA9n2n49BA",
        "BAACAgUAAxkBAAM6azLWDAY2CIKRcHe0k1i3tj0F7xEAAskmAAJiY0hVRf_MOqAoIKI9BA",
        "BAACAgUAAxkBAAM7azLWDKdxUkTSE6kg53NxD6YXaFUAAsomAAJiY0hVtLO-C1q1Z-o9BA",
    ],
    "3": [
        "BAACAgUAAxkBAANBazLWOwie6-IZ3QJ2kv90fnJPeeQAAtgmAAJiY0hV80UdA6id5z89BA",
        "BAACAgUAAxkBAANCazLWO6g29tRaAUvgdv7EzCfZji4AAtcmAAJiY0hVAAEsqUtjoyekPQQ",
        "BAACAgUAAxkBAANDazLWO3bHNbO6Zxfhl3rYIeXDuhgAAtkmAAJiY0hVDQ0HdTuyj1k9BA",
        "BAACAgUAAxkBAANEazLWO6f2sYGhIS-6ml79hUPeWKIAAtomAAJiY0hV_LP7ZZubZSI9BA",
        "BAACAgUAAxkBAANFazLWO3PoW9vXQ6m9hkDn8HO2ePMAAtwmAAJiY0hV34T8ZrAaHC49BA",
        "BAACAgUAAxkBAANGazLWO17ytGUNnBkkez-t801rJlkAAt0mAAJiY0hVN2431Fz1b9w9BA",
    ],
    "4": [
        "BAACAgUAAxkBAANNazLWazoi7nW3v7wG8XIX82PUhAAD0CYAAmJjSFWeRjfWvy2vJj0E",
        "BAACAgUAAxkBAANOazLWa4oLDaOzPaVNkpLf6qirHBQAAtEmAAJiY0hVqbwk2j5rqdo9BA",
        "BAACAgUAAxkBAANPazLWawUB4sctHMW9HWgP8KmA0toAAtImAAJiY0hViFXYtbuWrp09BA",
        "BAACAgUAAxkBAANQazLWaybQQoq0zzSw4VozOv42c9QAAtMmAAJiY0hVmm_cM323-gQ9BA",
        "BAACAgUAAxkBAANRazLWa9-k6YRk2a8-K0rNmwk3xWgAAtUmAAJiY0hVhNDh-t1eDe09BA",
        "BAACAgUAAxkBAANSazLWaw9H79BQc2Qj6rp17XEP8IIAAtQmAAJiY0hVs5QHJXHFYes9BA",
    ],
    "5": [
        "BAACAgUAAxkBAANZazLWqIb3m-0DzzpaUD4NVN-ouoUAAt4mAAJiY0hV2bEJOR78VYA9BA",
        "BAACAgUAAxkBAANaazLWqLmcvsWsSpolAhMMDCCe6A0AAt8mAAJiY0hVOdT_nRjGgvE9BA",
        "BAACAgUAAxkBAANbazLWqGzgfkZu7pgCizO5HqeJdxkAAuAmAAJiY0hVc7ssYeJYeA09BA",
        "BAACAgUAAxkBAANcazLWqIfpTRG5-5CJt80MKu1kGFAAAuEmAAJiY0hVcvOOXrh2FGs9BA",
        "BAACAgUAAxkBAANdazLWqJEiGZjCeK7rn2S5k35nBPEAAuImAAJiY0hVdAWsG3zbCC09BA",
        "BAACAgUAAxkBAANeazLWqHbJZo8n2ljQJ9KE19eNGSAAAuMmAAJiY0hVq11gFFf1HZY9BA",
        "BAACAgUAAxkBAANfazLWqGdW6Z9v9hVVFqZzZSTdEz8AAuQmAAJiY0hVP5gNmNwKtJc9BA",
        "BAACAgUAAxkBAANgazLWqLSJl41m8hF4-A6xKc2oivQAAuUmAAJiY0hVj64dPlV-mPE9BA",
        "BAACAgUAAxkBAANhazLWqNVT8d_IiCJY1p85OkTYzbMAAuYmAAJiY0hVeJjaHWVDTlk9BA",
    ],
    "6": [],
    "7": [
        "BAACAgUAAxkBAANrazLW60ii8TZoD9eMhtB5Mi3FOz4AAucmAAJiY0hVGBH6vIYU5uA9BA",
        "BAACAgUAAxkBAANsazLW6z7cx6evWIcPUtK7HzHMObsAAugmAAJiY0hVXn1fHWSI33s9BA",
        "BAACAgUAAxkBAANtazLW623dtYe8JI96IkcpWCcoco0AAukmAAJiY0hVAbl9Ek3pNN89BA",
        "BAACAgUAAxkBAANuazLW6-H3c0IiF5yOMftQpAYDfkEAAusmAAJiY0hVQcUWDLMVQak9BA",
        "BAACAgUAAxkBAANvazLW6y2uY64Rh5M7OCun-rAqIM0AAuomAAJiY0hVNSExo1NpguA9BA",
        "BAACAgUAAxkBAANwazLW6ziDt-IW77lxwbWSjmHNOecAAuwmAAJiY0hV6fo6LnQ_agk9BA",
        "BAACAgUAAxkBAANxazLW627DHHufxTwZva6dAk139KQAAu0mAAJiY0hVWmOuq3bOI1M9BA",
        "BAACAgUAAxkBAANyazLW6xD9XZezQ5eX3RHcgLaUxZUAAu4mAAJiY0hVoGh-NFheS1U9BA",
    ],
    "8": [
        "BAACAgUAAxkBAAN7azLXOZpYhpc98iNe8Z7fbQzHlwQAAycAAmJjSFWUyzcnjxzmWD0E",
        "BAACAgUAAxkBAAN8azLXOcCZo31Oa2DV8w9YE2bz5_kAAgEnAAJiY0hVeVFQ90Yjafo9BA",
        "BAACAgUAAxkBAAN9azLXObL-kvrwq2mlbmglqT3tQR4AAgInAAJiY0hVnkTNkPPUv5o9BA",
        "BAACAgUAAxkBAAN-azLXOcq4UYBdF6lXOegRjTc_K_AAAgMnAAJiY0hVmS_Qfg06zxY9BA",
        "BAACAgUAAxkBAAN_azLXOSMjKE6NmvrcEXlYXKlaEh4AAgQnAAJiY0hVTj9QKgfRuHo9BA",
        "BAACAgUAAxkBAAOAazLXOfgaBlHTAqdUU17PBn60B5wAAgUnAAJiY0hV1YU66YNDRpc9BA",
    ],
    "9": [
        "BAACAgUAAxkBAAMsazLVzw0OlZB1wbO6W9Pob5X_-EEAAsQiAAIFZ4BVOBNuxUkhGWE9BA",
        "BAACAgUAAxkBAAOIazLXkeYscAoZEJRZvTxUjT9MEv0AAsUiAAIFZ4BV30Y5_oniokE9BA",
        "BAACAgUAAxkBAAMtazLVz58narv0gAXVh--zM2KCyGIAAsgiAAIFZ4BVewuAmaZYwKk9BA",
        "BAACAgUAAxkBAAOKazLXkS_SCWhLGpG8nH9PraN6guwAAsciAAIFZ4BVmBgQkfvBCQs9BA",
        "BAACAgUAAxkBAAOLazLXkSdPLjvpsHJSRGH4SCn7oGoAAsoiAAIFZ4BVKlOGSbiYeTU9BA",
        "BAACAgUAAxkBAAOMazLXkQTouAS8rN6XCpSlm5iLIRoAAswiAAIFZ4BVvHzLs3s_nzQ9BA",
        "BAACAgUAAxkBAAONazLXkZNizWyyyhLy3e0_91wDAhMAAs0iAAIFZ4BVAqQ8gDgapU89BA",
        "BAACAgUAAxkBAAOOazLXkSXeZt-SLBUuUa-3olO80-YAAs4iAAIFZ4BV4eSXVYv5a_09BA",
        "BAACAgUAAxkBAAOPazLXkVYdbMqMZQ4O1poaASagtOYAAs8iAAIFZ4BVAYDNluyzm6Q9BA",
        "BAACAgUAAxkBAAOQazLXkUnUklH8mh50j7bxWY1Ud70AAtAiAAIFZ4BVSrhRMVYZV909BA",
    ],
    "10": [
        "BAACAgUAAxkBAAObazLX-wABu7n7gSrqVizx9q-F6pwFAAKjIgACBWeAVU7P_850sSufPQQ",
        "BAACAgUAAxkBAAOcazLX-1f6dCyxXQtwFtMBQRe1cAIAAqwiAAIFZ4BV3HjkeL1wIYU9BA",
        "BAACAgUAAxkBAAOdazLX-71PMLmJwoY7IogAAad9EHn4AAKtIgACBWeAVaLJrV213JlLPQQ",
        "BAACAgUAAxkBAAOeazLX-xMl4_7KUoraLfY3KyGLeL4AArgiAAIFZ4BVqkfo2RB74yw9BA",
    ],
    "11": [
        "BAACAgUAAxkBAAMoazLVz0YP8QcLiMrbvQaDJLrJtrMAApImAAJiY0hVGh61Xbjazhg9BA",
        "BAACAgUAAxkBAAM6azLWDAY2CIKRcHe0k1i3tj0F7xEAAskmAAJiY0hVRf_MOqAoIKI9BA",
        "BAACAgUAAxkBAANBazLWOwie6-IZ3QJ2kv90fnJPeeQAAtgmAAJiY0hV80UdA6id5z89BA",
        "BAACAgUAAxkBAANFazLWO3PoW9vXQ6m9hkDn8HO2ePMAAtwmAAJiY0hV34T8ZrAaHC49BA",
        "BAACAgUAAxkBAANeazLWqHbJZo8n2ljQJ9KE19eNGSAAAuMmAAJiY0hVq11gFFf1HZY9BA",
        "BAACAgUAAxkBAANgazLWqLSJl41m8hF4-A6xKc2oivQAAuUmAAJiY0hVj64dPlV-mPE9BA",
        "BAACAgUAAxkBAAOpazLYUehiHakb-XQ1lL-nXyDdw6cAAvUmAAJiY0hVTAtZhMc3kZQ9BA",
        "BAACAgUAAxkBAAOqazLYUejzyRhhF9FGCdsSoQ9kBNkAAv8mAAJiY0hVoAABCded8iaUPQQ",
        "BAACAgUAAxkBAAN-azLXOcq4UYBdF6lXOegRjTc_K_AAAgMnAAJiY0hVmS_Qfg06zxY9BA",
        "BAACAgUAAxkBAAOsazLYUSFCJXoeoz4e8lBYu4h0b-gAAqIiAAIFZ4BVHmUGFxYgCmM9BA",
        "BAACAgUAAxkBAAOtazLYUUzoONl7VpNqwoiYbU_KTm8AAqciAAIFZ4BVRGZZYWtcqKo9BA",
        "BAACAgUAAxkBAAOuazLYUZqedXDF-ZmWxpJ2dB687SsAAqgiAAIFZ4BVL9dGJt5rFtI9BA",
        "BAACAgUAAxkBAAOvazLYUa7kdomgNWjrt8yLZJ0yfmkAAqkiAAIFZ4BVN4PIdHK4ero9BA",
        "BAACAgUAAxkBAAOwazLYUT-OTAQMlTY9BatfiZJptQwAAqoiAAIFZ4BVmpguASCtDf09BA",
        "BAACAgUAAxkBAAOxazLYUZdMSG4AAXi9wwooBt_VTYdfAAKyIgACBWeAVXkI3yYku4wyPQQ",
    ],
}

# Photo keys (same tarika: bot ko photo bhejo)
WELCOME_PHOTOS = []   # ["KEY_1", "KEY_2"]
QR_PHOTO = "AgACAgUAAxkBAAIBI2sy425ldTgkZX1se6LIQOr6xZVEAAKUGWsb9seYVRs97Sk86faaAQADAgADeQADPQQ"         # "KEY"

WELCOME = """🥂Premium Collection🥂

PREMIUM ADULT COLLECTION
UNLOCKED🫶🫶

HD + Ultra-Fresh Videos Available Now

💦Mom-Son Fantasy
💦Brother-Sister Taboo
💦Aunty & Bhabhi Desi Hot
💦Teen Indian (18+)
💦Instagram Reels Stars
💦Desi Bhabhi & Aunty Series
💦Foreigner & International
💦Hardcore & Roleplay Collection
💦CH*LD-P*RN
SLEEPING💦💦
All Categories in One Package
Full HD Quality✨
Instant Delivery✨
100% Working & Updated Links✨

  
👇FREE CHANNEL👇
https://t.me/+5LRayEKJO3Q0NDY1"""
MENU_NOTE = "⚡ Delivery: instant after verification ✅"
CUSTOMER_MSG = ("🎬 Preview ended!\n\n💖 Pasand aaya? "
                "Tap ✅ Confirm to buy this pack.")
CUSTOMER_MSGS = {
    "1": """🔥 YOUR SELECTED PACK IS👇🏻👇🏻
CHILD POM🌚🫰🏻

Price
₹75💸

DESCRIPTION:-
NOTE VIDEOS FILE EK ALAG GROUP ME HAI 2000+ VIDEOS AND 500+ PHOTOS 📷

NOTE :- LINK PAYMENT SCREENSHOT KE BAAD TURANT YHA AVAILABLE HO JAYE GI..!💋""",
    "2": """💎 YOUR SELECTED PACK IS👇🏻👇🏻
GAYY MIX🌚❤️

Price
₹45💸

DESCRIPTION:-
NOTE VIDEOS FILE EK ALAG GROUP ME HAI 2000+ VIDEOS AND 500+ PHOTOS 📷

NOTE :- LINK PAYMENT SCREENSHOT KE BAAD TURANT YHA AVAILABLE HO JAYE GI..!💋""",
    "3": """👑 YOUR SELECTED PACK IS👇🏻👇🏻
INSTA LEAK🌚❣️

Price
₹55💸

DESCRIPTION:-
NOTE VIDEOS FILE EK ALAG GROUP ME HAI 2000+ VIDEOS AND 500+ PHOTOS 📷

NOTE :- LINK PAYMENT SCREENSHOT KE BAAD TURANT YHA AVAILABLE HO JAYE GI..!💋""",
    "4": """⭐YOUR SELECTED PACK IS👇🏻👇🏻
UNCLE ANTY🌚💋

Price
₹35💸

DESCRIPTION:-
NOTE VIDEOS FILE EK ALAG GROUP ME HAI 2000+ VIDEOS AND 500+ PHOTOS 📷

NOTE :- LINK PAYMENT SCREENSHOT KE BAAD TURANT YHA AVAILABLE HO JAYE GI..!💋 """,
    "5": """🎁 YOUR SELECTED PACK IS👇🏻👇🏻
SNAPCHAT 🌚💋

Price
₹40💸

DESCRIPTION:-
NOTE VIDEOS FILE EK ALAG GROUP ME HAI 2000+ VIDEOS AND 500+ PHOTOS 📷

NOTE :- LINK PAYMENT SCREENSHOT KE BAAD TURANT YHA AVAILABLE HO JAYE GI..!💋""",
    "6": """🚀 YOUR SELECTED PACK IS👇🏻👇🏻
R@PE 🌚💋

Price
₹55💸

DESCRIPTION:-
NOTE VIDEOS FILE EK ALAG GROUP ME HAI 2000+ VIDEOS AND 500+ PHOTOS 📷

NOTE :- LINK PAYMENT SCREENSHOT KE BAAD TURANT YHA AVAILABLE HO JAYE GI..!💋""",
    "7": """💖 YOUR SELECTED PACK IS👇🏻👇🏻
DESI MAAL🌚💖

Price
₹35💸

DESCRIPTION:-
NOTE VIDEOS FILE EK ALAG GROUP ME HAI 2000+ VIDEOS AND 500+ PHOTOS 📷

NOTE :- LINK PAYMENT SCREENSHOT KE BAAD TURANT YHA AVAILABLE HO JAYE GI..!💋""",
    "8": """🌟 YOUR SELECTED PACK IS👇🏻👇🏻
SHUBHASHREE 🌚

Price
₹35💸

DESCRIPTION:-
NOTE VIDEOS FILE EK ALAG GROUP ME HAI 2000+ VIDEOS AND 500+ PHOTOS 📷

NOTE :- LINK PAYMENT SCREENSHOT KE BAAD TURANT YHA AVAILABLE HO JAYE GI..!💋""",
    "9": """🏆 YOUR SELECTED PACK IS👇🏻👇🏻
CP+MOM SON🌚🫰🏻

Price
₹120💸

DESCRIPTION:-
NOTE VIDEOS FILE EK ALAG GROUP ME HAI 30000+ VIDEOS AND 1500+ PHOTOS 📷

NOTE :- LINK PAYMENT SCREENSHOT KE BAAD TURANT YHA AVAILABLE HO JAYE GI..!💋""",
    "10": """⚡ YOUR SELECTED PACK IS👇🏻👇🏻
VIP- 1🌚🫰🏻

Price
₹119💸

DESCRIPTION:-
NOTE VIDEOS FILE EK ALAG GROUP ME HAI 10000+ VIDEOS AND 700+ PHOTOS 📷

NOTE :- LINK PAYMENT SCREENSHOT KE BAAD TURANT YHA AVAILABLE HO JAYE GI..!💋""",
    "11": """🎉 YOUR SELECTED PACK IS👇🏻👇🏻
ALL IN ONE 🌚🫰🏻

Price
₹250💸

DESCRIPTION:-
NOTE VIDEOS FILE EK ALAG GROUP ME HAI 50000+ VIDEOS AND 3500+ PHOTOS 📷

NOTE :- LINK PAYMENT SCREENSHOT KE BAAD TURANT YHA AVAILABLE HO JAYE GI..!💋""",
}
PAY_TEXT = ("💳 Scan the QR or pay to this UPI ID:\n\n👉 {upi}\n\n"
            "📸 Then tap Send Screenshot.")
ASK_SHOT = "📸 Send your payment screenshot here as a photo 👇"
FINAL = "🎉 Screenshot received!\n⏳ Admin will verify it soon."
REPORT_TEXT = ("📝 Send your query or screenshot below 📸\n\n"
               "⚠️ You can send only one message until the admin replies ⏳")
WAIT_ALERT = "⏳ Your message is already sent. Please wait for the admin's reply."
HOW_TO = ("📖 How To Use\n\n1️⃣ Tap a pack\n2️⃣ Watch the preview (only once 👀)\n"
          "3️⃣ Tap Confirm and pay\n4️⃣ Send payment screenshot 📸\n"
          "5️⃣ Admin verifies ✅\n6️⃣ Get your pack 🎁")
# ==============================

DATA_FILE = "data.json"
data = {"videos": {}, "links": {}, "image": None, "bought": {},
        "welcome_photos": [], "seen": {}, "pending": [], "proof": PROOF_LINK}
if os.path.exists(DATA_FILE):
    with open(DATA_FILE) as f:
        data.update(json.load(f))


def save():
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)


def button(text, action, color=None):
    return InlineKeyboardButton(text, callback_data=action,
                                api_kwargs={"style": color} if color else None)


def keyboard(*rows):
    return InlineKeyboardMarkup(list(rows))


def back():
    return button("🔙 Back", "menu", "danger")


def menu():
    packs = [button(name, f"pack:{i}", "primary") for i, name in enumerate(PACKS, 1)]
    rows = [packs[i:i + 2] for i in range(0, len(packs), 2)]
    rows.append([button("📖 How To Use", "how", "success"),
                 button("🆘 Report Issue", "report", "danger")])
    if data["proof"] or PROOF_LINK:
        rows.append([InlineKeyboardButton("✅ Proof 📢", url=data["proof"] or PROOF_LINK, api_kwargs={"style": "success"})])
    else:
        rows.append([button("✅ Proof 📢", "proof", "success")])
    return keyboard(*rows)


async def remove(bot, chat_id, message_id):
    try:
        await bot.delete_message(chat_id, message_id)
    except TelegramError:
        pass


async def remove_later(bot, chat_id, ids):
    await asyncio.sleep(20)
    for message_id in ids:
        await remove(bot, chat_id, message_id)


async def clear_menu(chat_id, context):
    for message_id in context.chat_data.pop("menu_ids", []):
        await remove(context.bot, chat_id, message_id)


async def show_menu(chat_id, context):
    old = context.chat_data.get("menu_ids", [])
    text = f"{data.get('welcome', WELCOME)}\n\n{MENU_NOTE}"
    photos = data["welcome_photos"] or WELCOME_PHOTOS
    ids = []
    if len(photos) == 1:
        sent = await context.bot.send_photo(chat_id, photos[0], caption=text[:1024],
                                            reply_markup=menu())
    else:
        if photos:
            album = await context.bot.send_media_group(
                chat_id, [InputMediaPhoto(p) for p in photos])
            ids += [m.message_id for m in album]
        sent = await context.bot.send_message(chat_id, text, reply_markup=menu())
    ids.append(sent.message_id)
    context.chat_data["menu_ids"] = ids
    for message_id in old:
        await remove(context.bot, chat_id, message_id)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.pop("waiting", None)
    chat_id = update.effective_chat.id
    last = update.message.message_id
    # new menu first, so the chat is never empty
    await show_menu(chat_id, context)
    for pack in data["bought"].get(str(chat_id), []):
        link = data["links"].get(pack)
        if link:
            await context.bot.send_message(
                chat_id, f"🎁 Your {PACKS[int(pack) - 1]}: {link}", protect_content=True)
    try:
        await context.bot.delete_messages(chat_id, list(range(max(1, last - 99), last + 1)))
    except TelegramError:
        pass


async def preview(chat_id, user_id, pack, old_id, context):
    sent = []
    try:
        videos = list(dict.fromkeys(VIDEOS.get(pack, []) + data["videos"].get(pack, [])))
        seen = data["seen"].get(str(user_id), [])
        watched = pack in seen and user_id != ADMIN_ID
        keys = keyboard([button("✅ Confirm", f"buy:{pack}", "success"), back()])
        if videos and not watched:
            for i in range(0, len(videos), 10):
                group = videos[i:i + 10]
                if len(group) == 1:
                    sent.append(await context.bot.send_video(
                        chat_id, group[0], protect_content=True, has_spoiler=True))
                else:
                    sent += await context.bot.send_media_group(
                        chat_id, [InputMediaVideo(v, has_spoiler=True) for v in group],
                        protect_content=True)
            seen = data["seen"].setdefault(str(user_id), [])
            if pack not in seen:
                seen.append(pack)
                save()
            await clear_menu(chat_id, context)
            await remove(context.bot, chat_id, old_id)
            timer = await context.bot.send_message(chat_id, f"⏳ {DELETE_AFTER}")
            sent.append(timer)
            # message turant, timer ke neeche
            await context.bot.send_message(chat_id, CUSTOMER_MSGS.get(pack, CUSTOMER_MSG), reply_markup=keys)
            for left in range(DELETE_AFTER - 1, -1, -1):
                await asyncio.sleep(1)
                try:
                    await timer.edit_text(f"⏳ {left}" if left else "💥")
                except TelegramError:
                    pass
        else:
            text = CUSTOMER_MSGS.get(pack, CUSTOMER_MSG)
            if watched:
                text = "👀 You have already watched this preview.\n\n💖 Tap ✅ Confirm to buy this pack."
            await context.bot.send_message(chat_id, text, reply_markup=keys)
            await clear_menu(chat_id, context)
            await remove(context.bot, chat_id, old_id)
    finally:
        for message in sent:
            await remove(context.bot, chat_id, message.message_id)
        context.user_data["busy"] = False


async def admin_button(q, action, arg, context):
    user_id, pack = arg.split(":")
    if action == "ok":
        link = data["links"].get(pack)
        if not link:
            return await context.bot.send_message(
                GROUP_ID, f"⚠️ No link set. Use /setlink {pack} <link>")
        await context.bot.send_message(
            int(user_id), f"🎉 Payment verified ✅\n\n🎁 Your pack: {link}", protect_content=True)
        bought = data["bought"].setdefault(user_id, [])
        if pack not in bought:
            bought.append(pack)
            save()
        result = "✅ Approved"
    else:
        await context.bot.send_message(
            int(user_id), "❌ Payment not verified.\nSend /start and use 🆘 Report Issue.")
        result = "❌ Rejected"
    await q.edit_message_caption(f"{q.message.caption}\n\n{result} by {q.from_user.first_name}")


async def on_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    action, _, arg = q.data.partition(":")
    chat_id = q.message.chat.id
    user_id = q.from_user.id

    if action == "report" and user_id in data["pending"]:
        return await q.answer(WAIT_ALERT, show_alert=True)
    if action == "proof":
        return await q.answer("📢 Proof channel coming soon!", show_alert=True)
    await q.answer()

    if action in ("ok", "no"):
        if chat_id == GROUP_ID:
            await admin_button(q, action, arg, context)
        return

    context.user_data.pop("waiting", None)
    old_id = q.message.message_id

    if action == "pack":
        if not context.user_data.get("busy"):
            context.user_data["busy"] = True
            context.application.create_task(
                preview(chat_id, user_id, arg, old_id, context))
        return

    if action == "menu":
        await show_menu(chat_id, context)
    elif action == "how":
        await context.bot.send_message(chat_id, HOW_TO, reply_markup=keyboard([back()]))
    elif action == "report":
        context.user_data["waiting"] = "report"
        await context.bot.send_message(chat_id, REPORT_TEXT, reply_markup=keyboard([back()]))
    elif action == "buy":
        text = PAY_TEXT.format(upi=UPI_ID)
        keys = keyboard([button("📸 Send Your Screenshot", f"shot:{arg}", "success")], [back()])
        qr = data["image"] or QR_PHOTO
        if qr:
            await context.bot.send_photo(chat_id, qr, caption=text, reply_markup=keys)
        else:
            await context.bot.send_message(chat_id, text, reply_markup=keys)
    elif action == "shot":
        context.user_data["waiting"] = "shot"
        context.user_data["pack"] = arg
        context.bot.send_message(
                        chat_id,
            f"📸 Send Payment Screenshot\n\n💰 ₹{PRICES[arg]}\n\n"
            "Upload the screenshot of your successful payment here as a photo.",
            reply_markup=keyboard([back()]))
    if action != "menu":
        await clear_menu(chat_id, context)
        await remove(context.bot, chat_id, old_id)


async def on_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    m = update.message
    user = update.effective_user
    who = f"👤 {user.full_name} (@{user.username or 'no username'})\nID: {user.id}"
    waiting = context.user_data.get("waiting")

    # admin ko video/photo ki key milegi
    if user.id == ADMIN_ID and not waiting and (m.video or m.photo):
        file_id = m.video.file_id if m.video else m.photo[-1].file_id
        return await m.reply_text(f"🔑 Key:\n<code>{file_id}</code>",
                                  parse_mode="HTML")

    if waiting == "shot" and m.photo:
        pack = context.user_data["pack"]
        await context.bot.send_photo(
            GROUP_ID, m.photo[-1].file_id,
            caption=f"💰 Payment: {PACKS[int(pack) - 1]}\n{who}",
            reply_markup=keyboard([button("✅ Approve", f"ok:{user.id}:{pack}", "success"),
                                   button("❌ Reject", f"no:{user.id}:{pack}", "danger")]))
        context.user_data.pop("waiting")
        await m.reply_text(FINAL, reply_markup=keyboard([back()]))
    elif waiting == "report" and (m.text or m.photo):
        context.user_data.pop("waiting")
        if user.id in data["pending"]:
            return await m.reply_text(WAIT_ALERT)
        data["pending"].append(user.id)  # lock before sending
        save()
        head = f"🆘 Issue from\n{who}\n\n"
        try:
            if m.photo:
                await context.bot.send_photo(GROUP_ID, m.photo[-1].file_id,
                                             caption=(head + (m.caption or ""))[:1024])
            else:
                await context.bot.send_message(GROUP_ID, (head + m.text)[:4000])
        except TelegramError:
            data["pending"].remove(user.id)
            save()
            return await m.reply_text("⚠️ Could not send. Please try again.",
                                      reply_markup=keyboard([back()]))
        await m.reply_text("✅ Sent to admin! Please wait for the reply ⏳",
                           reply_markup=keyboard([back()]))
    elif waiting == "shot":
        await m.reply_text("📸 Please send the screenshot as a photo.")
    elif user.id != ADMIN_ID:
        await m.reply_text("👋 Send /start to see the menu.")


async def group_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    m = update.message
    original = m.reply_to_message
    for line in (original.text or original.caption or "").splitlines():
        if line.startswith("ID: "):
            user_id = int(line[4:])
            if m.text:
                await context.bot.send_message(user_id, f"👨‍💻 Admin: {m.text}")
            else:
                await context.bot.send_photo(
                    user_id, m.photo[-1].file_id,
                    caption=f"👨‍💻 Admin: {m.caption or ''}"[:1024])
            if user_id in data["pending"]:
                data["pending"].remove(user_id)
                save()
            return


async def show_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"🆔 ID: {update.effective_chat.id}")


async def add_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    m = update.message
    target = m.reply_to_message
    valid = [str(i) for i in range(1, len(PACKS) + 1)]
    if not (context.args and context.args[0] in valid and target and target.video):
        return await m.reply_text(f"Reply to a video with: /add 1 (1-{len(PACKS)})")
    videos = data["videos"].setdefault(context.args[0], [])
    videos.append(target.video.file_id)
    save()
    done = await m.reply_text(f"✅ Added. Pack {context.args[0]} now has {len(videos)} video(s).")
    context.application.create_task(remove_later(
        context.bot, m.chat.id, [target.message_id, m.message_id, done.message_id]))


async def clear_videos(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
           return await update.message.reply_text("Use: /clear 1")
    pack = context.args[0]
    data["videos"].pop(pack, None)
    # new demo can be watched again
    for seen in data["seen"].values():
        if pack in seen:
            seen.remove(pack)
    save()
    await update.message.reply_text("🗑 Cleared.")


async def set_link(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) != 2:
        return await update.message.reply_text("Use: /setlink 1 https://...")
    data["links"][context.args[0]] = context.args[1]
    save()
    await update.message.reply_text("🔗 Link saved.")


async def set_proof(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) != 1 or not context.args[0].startswith("https://"):
        return await update.message.reply_text("Use: /setproof https://t.me/yourchannel")
    data["proof"] = context.args[0]
    save()
    await update.message.reply_text("📢 Proof link saved.")


async def set_image(update: Update, context: ContextTypes.DEFAULT_TYPE):
    target = update.message.reply_to_message
    if not (target and target.photo):
        return await update.message.reply_text("Reply to your QR photo with: /setqr")
    data["image"] = target.photo[-1].file_id
    save()
    await update.message.reply_text("✅ QR saved.")


async def add_welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    target = update.message.reply_to_message
    if not (target and target.photo):
        return await update.message.reply_text("Reply to a photo with: /addwelcome")
    if len(data["welcome_photos"]) >= 10:
        return await update.message.reply_text("⚠️ Max 10 photos. Use /clearwelcome")
    data["welcome_photos"].append(target.photo[-1].file_id)
    save()
    await update.message.reply_text(
        f"🖼 Added. Welcome photos: {len(data['welcome_photos'])}")


async def clear_welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    data["welcome_photos"] = []
    save()
    await update.message.reply_text("🗑 Welcome photos cleared.")


async def set_welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    parts = update.message.text.split(None, 1)
    if len(parts) < 2:
        return await update.message.reply_text("Use: /setwelcome Your message")
    data["welcome"] = parts[1]
    save()
    await update.message.reply_text("✅ Welcome message saved.")

def keep_alive():
    import threading
    from http.server import BaseHTTPRequestHandler, HTTPServer

    class Ping(BaseHTTPRequestHandler):
        def do_HEAD(self):
            self.send_response(200)
            self.end_headers()

        def do_GET(self):
            self.do_HEAD()
            self.wfile.write(b"OK")

    server = HTTPServer(("0.0.0.0", int(os.environ.get("PORT", 10000))), Ping)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    
def main():
    app = Application.builder().token(BOT_TOKEN).build()
    private = filters.ChatType.PRIVATE
    admin = filters.User(ADMIN_ID) & private

    app.add_handler(CommandHandler("start", start, filters=private))
    app.add_handler(CommandHandler("id", show_id))
    for name, func in [("add", add_video), ("clear", clear_videos), ("setlink", set_link),
                       ("setproof", set_proof), ("setqr", set_image),
                       ("setimage", set_image), ("addwelcome", add_welcome),
                       ("clearwelcome", clear_welcome), ("setwelcome", set_welcome)]:
        app.add_handler(CommandHandler(name, func, filters=admin))
    app.add_handler(CallbackQueryHandler(on_button))
    app.add_handler(MessageHandler(
        filters.Chat(GROUP_ID) & filters.REPLY & (filters.TEXT | filters.PHOTO)
        & ~filters.COMMAND, group_reply))
    app.add_handler(MessageHandler(private & ~filters.COMMAND, on_message))
    keep_alive()
    app.run_polling()


if __name__ == "__main__":
    main()
             
