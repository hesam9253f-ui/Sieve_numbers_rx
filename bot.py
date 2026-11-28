"""bot.py — نقطهٔ ورود ربات"""
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters
from config import BOT_TOKEN, VERSION
from handlers.start import start_command
from handlers.menu import menu_command, menu_start_callback, menu_learn_callback, menu_about_callback, back_main_callback
from handlers.range import menu_range_callback, numeric_input_handler
from handlers.result import (
    res_first_callback, res_second_callback, res_last_callback, res_stats_callback,
    res_stages_callback, res_multipliers_callback, res_check_number_callback
)

logging.basicConfig(format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO)
logger = logging.getLogger(__name__)

def main():
    if not BOT_TOKEN:
        print("❌ BOT_TOKEN یافت نشد. فایل .env را بررسی کنید.")
        return
    print(f"🚀 در حال راه‌اندازی ربات غربال سریع (نسخهٔ {VERSION})...")
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CommandHandler("menu", menu_command))

    app.add_handler(CallbackQueryHandler(menu_start_callback, pattern="^menu_start$"))
    app.add_handler(CallbackQueryHandler(menu_range_callback, pattern="^menu_range$"))
    app.add_handler(CallbackQueryHandler(menu_learn_callback, pattern="^menu_learn$"))
    app.add_handler(CallbackQueryHandler(menu_about_callback, pattern="^menu_about$"))
    app.add_handler(CallbackQueryHandler(back_main_callback, pattern="^back_main$"))

    app.add_handler(CallbackQueryHandler(res_first_callback, pattern="^res_first$"))
    app.add_handler(CallbackQueryHandler(res_second_callback, pattern="^res_second$"))
    app.add_handler(CallbackQueryHandler(res_last_callback, pattern="^res_last$"))
    app.add_handler(CallbackQueryHandler(res_stats_callback, pattern="^res_stats$"))
    app.add_handler(CallbackQueryHandler(res_stages_callback, pattern="^res_stages$"))
    app.add_handler(CallbackQueryHandler(res_multipliers_callback, pattern="^res_multipliers$"))
    app.add_handler(CallbackQueryHandler(res_check_number_callback, pattern="^res_check_number$"))

    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, numeric_input_handler))

    print("✅ ربات آماده‌ست. برای توقف Ctrl+C بزنید.")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
