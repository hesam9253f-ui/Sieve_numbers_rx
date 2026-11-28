"""handlers/menu.py — منوی اصلی و بخش‌های ثابت"""
from telegram import Update
from telegram.ext import ContextTypes
from config import PROJECT_NAME, PROJECT_NAME_FA, CREATOR, VERSION
from keyboards.inline import main_menu_keyboard, back_to_menu_keyboard

MENU_TEXT = """🏠 منوی اصلی\n\nیکی از گزینه‌های زیر را انتخاب کنید:"""

LEARN_TEXT = """📚 توضیح روش غربال اراتستن

روش غربال چیه؟
روش غربال یک روش ساده و سریع برای پیدا کردن اعداد اول در یک محدوده‌ست.

عدد اول چیه؟
عددی که فقط دو مقسوم‌علیه داره: ۱ و خودش. مثل ۲، ۳، ۵، ۷، ۱۱، ۱۳، ...

عدد مرکب چیه؟
عددی که بیش از دو مقسوم‌علیه داره. مثل ۴، ۶، ۸، ۹، ۱۰، ۱۲، ...

مراحل غربال (مثال: ۱ تا ۵۰):
مرحلهٔ ۰ — خط زدن ۱: عدد ۱ نه اوله نه مرکب. پس در اولین قدم خط می‌خوره.
مرحلهٔ ۱ — با عدد ۲: کل محدوده رو با ۲ چک می‌کنیم. هر عددی که بر ۲ بخش‌پذیر باشه خط می‌خوره.
مرحلهٔ ۲ — با عدد ۳: مضرب‌های ۳ خط می‌خورن.
مرحلهٔ ۳ — با عدد ۵: مضرب‌های ۵ خط می‌خورن.
مرحلهٔ ۴ — با عدد ۷: مضرب‌های ۷ خط می‌خورن.

چرا تا جذر تقریبی؟
چون اگه عددی مرکب باشه، حتماً یک مقسوم‌علیه کوچک‌تر یا مساوی جذرش داره. برای ۵۰، جذر ۷ هست، پس تا ۷ کافیه."""

ABOUT_TEXT = f"""ℹ️ دربارهٔ ما

نام پروژه: {PROJECT_NAME}
نام فارسی: {PROJECT_NAME_FA}
سازنده: {CREATOR}
روش: غربال اراتستن
نسخه: {VERSION}
زبان برنامه‌نویسی: Python
محیط توسعه: Termux
هدف: آموزش و اجرای دقیق روش غربال عددهای اول"""

async def menu_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(MENU_TEXT, reply_markup=main_menu_keyboard())

async def menu_start_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(MENU_TEXT, reply_markup=main_menu_keyboard())

async def menu_learn_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(LEARN_TEXT, reply_markup=back_to_menu_keyboard())

async def menu_about_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(ABOUT_TEXT, reply_markup=back_to_menu_keyboard())

async def back_main_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(MENU_TEXT, reply_markup=main_menu_keyboard())
