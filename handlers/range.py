"""handlers/range.py — تعیین محدوده و اجرای غربال"""
from telegram import Update
from telegram.ext import ContextTypes
from keyboards.inline import back_to_menu_keyboard, main_menu_keyboard, result_keyboard
from keyboards.numeric import numeric_keypad_keyboard, remove_keyboard
from parsers import parse_range_input, validate_range, normalize_digits
from sieve import run_sieve, compute_stats
from utils.formatting import format_result_text, format_table_text

RANGE_PROMPT = """🔢 تعیین محدودهٔ غربال

محدودهٔ غربالی که می‌خواهید انجام دهید را مشخص کنید.

برای مثال:
۲۰۰_۳۰۰

علامت _ به معنی «تا» است.

پس از واردکردن محدوده، روی دکمهٔ تأیید بزنید."""

async def menu_range_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    context.user_data["range_buffer"] = ""
    context.user_data.pop("buffer_msg_id", None)
    await query.edit_message_text(RANGE_PROMPT, reply_markup=back_to_menu_keyboard())
    sent_msg = await query.message.reply_text(
        "📝 محدودهٔ فعلی: (خالی)\n\n⌨️ با دکمه‌های زیر محدوده را وارد کنید یا مستقیماً تایپ کنید:",
        reply_markup=numeric_keypad_keyboard(),
    )
    context.user_data["buffer_msg_id"] = sent_msg.message_id

async def numeric_input_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    if context.user_data.get("awaiting_number_check"):
        from handlers.result import number_check_text_handler
        await number_check_text_handler(update, context)
        return
    if "range_buffer" not in context.user_data:
        return
    buffer = context.user_data.get("range_buffer", "")
    if "پاک‌کردن" in text:
        buffer = buffer[:-1]
        context.user_data["range_buffer"] = buffer
        await _update_buffer_message(update, context, buffer)
        return
    if "حذف" in text:
        context.user_data["range_buffer"] = ""
        await _update_buffer_message(update, context, "")
        return
    if "تأیید محدوده" in text:
        await _handle_range_confirm(update, context, buffer)
        return
    if "بازگشت به منو" in text:
        context.user_data.pop("range_buffer", None)
        context.user_data.pop("buffer_msg_id", None)
        await update.message.reply_text("🏠 به منوی اصلی بازگشتید.", reply_markup=remove_keyboard())
        await update.message.reply_text("یکی از گزینه‌های زیر را انتخاب کنید:", reply_markup=main_menu_keyboard())
        return
    normalized = normalize_digits(text)
    if len(normalized) == 1 and (normalized.isdigit() or normalized == "_"):
        buffer += normalized
        context.user_data["range_buffer"] = buffer
        await _update_buffer_message(update, context, buffer)
        return
    if any(c.isdigit() for c in normalized):
        context.user_data["range_buffer"] = normalized
        await _handle_range_confirm(update, context, normalized)
        return

async def _update_buffer_message(update: Update, context: ContextTypes.DEFAULT_TYPE, buffer: str):
    text = f"📝 محدودهٔ فعلی: {buffer if buffer else '(خالی)'}\n\n⌨️ با دکمه‌های زیر محدوده را وارد کنید:"
    msg_id = context.user_data.get("buffer_msg_id")
    if msg_id:
        try:
            await context.bot.edit_message_text(
                chat_id=update.effective_chat.id, message_id=msg_id, text=text, reply_markup=numeric_keypad_keyboard()
            )
            return
        except Exception:
            pass
    sent_msg = await update.message.reply_text(text, reply_markup=numeric_keypad_keyboard())
    context.user_data["buffer_msg_id"] = sent_msg.message_id

async def _handle_range_confirm(update: Update, context: ContextTypes.DEFAULT_TYPE, buffer: str):
    if not buffer:
        await update.message.reply_text("⚠️ لطفاً ابتدا یک محدوده وارد کنید. مثلاً: 200_300", reply_markup=numeric_keypad_keyboard())
        return
    parsed = parse_range_input(buffer)
    if not parsed:
        await update.message.reply_text(f"❌ ورودی «{buffer}» معتبر نیست.\nمثال درست: 200_300", reply_markup=numeric_keypad_keyboard())
        return
    start, end = parsed
    valid, error = validate_range(start, end)
    if not valid:
        await update.message.reply_text(f"❌ {error}", reply_markup=numeric_keypad_keyboard())
        return
    await update.message.reply_text(f"⏳ در حال اجرای غربال محدودهٔ {start} تا {end}...")
    try:
        result = run_sieve(start, end)
        stats = compute_stats(result)
    except Exception as e:
        await update.message.reply_text(f"❌ خطا در اجرای غربال: {e}", reply_markup=remove_keyboard())
        return
    context.user_data["last_result"] = result
    context.user_data["last_stats"] = stats
    context.user_data["last_range"] = (start, end)
    context.user_data.pop("range_buffer", None)
    context.user_data.pop("buffer_msg_id", None)
    text = format_result_text(stats)
    await update.message.reply_text(text, reply_markup=result_keyboard())
    if (end - start + 1) <= 100:
        table = format_table_text(result)
        await update.message.reply_text(table)
    await update.message.reply_text("✅ غربال انجام شد.", reply_markup=remove_keyboard())
