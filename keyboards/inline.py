"""keyboards/inline.py — دکمه‌های شیشه‌ای"""
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from config import WEBAPP_URL, BOT_USERNAME

def main_menu_keyboard() -> InlineKeyboardMarkup:
    keyboard = [
        [InlineKeyboardButton("▶️ شروع", callback_data="menu_start")],
        [InlineKeyboardButton("🔢 محدودهٔ غربال", callback_data="menu_range")],
        [InlineKeyboardButton("📚 توضیح روش غربال", callback_data="menu_learn")],
        [InlineKeyboardButton("ℹ️ دربارهٔ ما", callback_data="menu_about")],
    ]
    return InlineKeyboardMarkup(keyboard)

def back_to_menu_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([[InlineKeyboardButton("🏠 بازگشت به منوی اصلی", callback_data="back_main")]])

def start_message_keyboard() -> InlineKeyboardMarkup:
    share_text = f"🤖 ربات غربال سریع\nبا این ربات می‌تونی اعداد اول رو پیدا کنی!\nhttps://t.me/{BOT_USERNAME}"
    share_url = f"https://t.me/share/url?url=https://t.me/{BOT_USERNAME}&text={share_text}"
    rows = [
        [InlineKeyboardButton("📤 به اشتراک‌گذاری", url=share_url)],
        [InlineKeyboardButton("🔢 شروع غربال", callback_data="menu_range")],
    ]
    if WEBAPP_URL:
        rows.append([InlineKeyboardButton("✨ باز کردن مینی‌اپ", web_app=WebAppInfo(url=WEBAPP_URL))])
    return InlineKeyboardMarkup(rows)

def result_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("1️⃣ اولین خط‌خورده", callback_data="res_first"), InlineKeyboardButton("2️⃣ دومین خط‌خورده", callback_data="res_second")],
        [InlineKeyboardButton("🔚 آخرین خط‌خورده", callback_data="res_last")],
        [InlineKeyboardButton("🔍 بررسی یک عدد", callback_data="res_check_number"), InlineKeyboardButton("📊 آمار کامل", callback_data="res_stats")],
        [InlineKeyboardButton("📋 نمایش مراحل", callback_data="res_stages"), InlineKeyboardButton("✖️ مضرب‌های آزمایش‌شده", callback_data="res_multipliers")],
        [InlineKeyboardButton("🔁 غربال محدودهٔ جدید", callback_data="menu_range"), InlineKeyboardButton("🏠 منوی اصلی", callback_data="back_main")],
    ])
