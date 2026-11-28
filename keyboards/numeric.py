"""keyboards/numeric.py — کیبورد عددی"""
from telegram import ReplyKeyboardMarkup

def numeric_keypad_keyboard() -> ReplyKeyboardMarkup:
    keyboard = [
        ["۱", "۲", "۳"],
        ["۴", "۵", "۶"],
        ["۷", "۸", "۹"],
        ["⌫ پاک‌کردن", "۰", "_"],
        ["🗑 حذف", "✅ تأیید محدوده"],
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True, input_field_placeholder="مثلاً ۲۰۰_۳۰۰")

def remove_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup([["🏠 بازگشت به منو"]], resize_keyboard=True)
