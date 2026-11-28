"""handlers/result.py — دکمه‌های زیر پیام نتیجهٔ غربال"""
from telegram import Update
from telegram.ext import ContextTypes
from keyboards.inline import main_menu_keyboard, result_keyboard, back_to_menu_keyboard
from parsers import parse_number
from utils.formatting import (
    format_number_check, format_stats_text, format_stages_text, format_multipliers_text, fa_num
)

def _get_result(context): return context.user_data.get("last_result")
def _get_stats(context): return context.user_data.get("last_stats")

async def res_first_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    r = _get_result(context)
    if not r or not r.deleted_order:
        await query.edit_message_text("⚠️ ابتدا یک غربال اجرا کنید.", reply_markup=main_menu_keyboard())
        return
    first = r.deleted_order[0]
    by = r.deleted_by.get(first, 0)
    explain = "این عدد در مرحلهٔ اولیه (خط زدن ۱) حذف شد." if by == 0 else f"این عدد با مضرب عدد اول {fa_num(by)} خط خورد."
    await query.edit_message_text(f"1️⃣ اولین عدد خط‌خورده\n\nعدد: {fa_num(first)}\n{explain}", reply_markup=result_keyboard())

async def res_second_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    r = _get_result(context)
    if not r or len(r.deleted_order) < 2:
        await query.edit_message_text("⚠️ دومین عدد خط‌خورده وجود ندارد.", reply_markup=result_keyboard())
        return
    second = r.deleted_order[1]
    by = r.deleted_by.get(second, 0)
    explain = f"با مضرب عدد اول {fa_num(by)}" if by else "در مرحلهٔ اولیه"
    await query.edit_message_text(f"2️⃣ دومین عدد خط‌خورده\n\nعدد: {fa_num(second)}\n{explain} خط خورد.", reply_markup=result_keyboard())

async def res_last_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    r = _get_result(context)
    if not r or not r.deleted_order:
        await query.edit_message_text("⚠️ ابتدا یک غربال اجرا کنید.", reply_markup=main_menu_keyboard())
        return
    last = r.deleted_order[-1]
    by = r.deleted_by.get(last, 0)
    explain = f"با مضرب عدد اول {fa_num(by)}" if by else "در مرحلهٔ اولیه"
    await query.edit_message_text(f"🔚 آخرین عدد خط‌خورده\n\nعدد: {fa_num(last)}\n{explain} خط خورد.", reply_markup=result_keyboard())

async def res_stats_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    s = _get_stats(context)
    if not s:
        await query.edit_message_text("⚠️ ابتدا یک غربال اجرا کنید.", reply_markup=main_menu_keyboard())
        return
    await query.edit_message_text(format_stats_text(s), reply_markup=result_keyboard())

async def res_stages_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    r = _get_result(context)
    if not r:
        await query.edit_message_text("⚠️ ابتدا یک غربال اجرا کنید.", reply_markup=main_menu_keyboard())
        return
    text = format_stages_text(r)
    if len(text) > 4000: text = text[:3900] + "\n\n... (ادامه کوتاه شد)"
    await query.edit_message_text(text, reply_markup=result_keyboard())

async def res_multipliers_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    r = _get_result(context)
    if not r:
        await query.edit_message_text("⚠️ ابتدا یک غربال اجرا کنید.", reply_markup=main_menu_keyboard())
        return
    text = format_multipliers_text(r)
    if len(text) > 4000: text = text[:3900] + "\n\n... (ادامه کوتاه شد)"
    await query.edit_message_text(text, reply_markup=result_keyboard())

async def res_check_number_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    r = _get_result(context)
    if not r:
        await query.edit_message_text("⚠️ ابتدا یک غربال اجرا کنید.", reply_markup=main_menu_keyboard())
        return
    context.user_data["awaiting_number_check"] = True
    await query.edit_message_text(
        f"🔍 بررسی یک عدد\n\nعددی که می‌خواهید بررسی شود را بفرستید.\n(باید بین {fa_num(r.start)} و {fa_num(r.end)} باشد)",
        reply_markup=back_to_menu_keyboard(),
    )

async def number_check_text_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.user_data.get("awaiting_number_check"): return
    text = update.message.text
    n = parse_number(text)
    if n is None:
        await update.message.reply_text("⚠️ لطفاً یک عدد معتبر بفرستید.")
        return
    r = _get_result(context)
    if not r:
        await update.message.reply_text("⚠️ ابتدا یک غربال اجرا کنید.")
        context.user_data.pop("awaiting_number_check", None)
        return
    text = format_number_check(n, r)
    context.user_data.pop("awaiting_number_check", None)
    await update.message.reply_text(text, reply_markup=result_keyboard())
