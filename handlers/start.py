"""handlers/start.py — پیام شروع"""
from telegram import Update
from telegram.ext import ContextTypes
from keyboards.inline import start_message_keyboard

START_TEXT = """سلام!

من ربات غربال سریع هستم. 🔢

با من می‌تونی محدودهٔ دلخواهت رو مشخص کنی و عددهای اول رو با روش غربال پیدا کنی.

من می‌تونم:

- عددهای اول و خط‌خورده رو مشخص کنم.
- مراحل غربال رو دقیق و مرتب نمایش بدم.
- مضرب‌های بررسی‌شده رو نشون بدم.
- آمار کامل غربال رو محاسبه کنم.

برای تجربه‌ای جذاب‌تر و گرافیکی‌تر، می‌تونی از مینی‌اپ من هم استفاده کنی؛ فقط روی دکمهٔ Open پایین بزن!

ربات رو به دوستات هم معرفی کن تا اونا هم ازش استفاده کنن. 🌟"""

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text(START_TEXT, reply_markup=start_message_keyboard())
