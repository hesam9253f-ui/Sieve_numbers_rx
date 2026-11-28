"""utils/formatting.py — قالب‌بندی متن"""
from sieve import SieveResult

_FA_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")

def fa_num(n) -> str:
    return str(n).translate(_FA_DIGITS)

def format_range(start: int, end: int) -> str:
    return f"{fa_num(start)} تا {fa_num(end)}"

def format_result_text(stats: dict) -> str:
    primes = stats["primes"]
    primes_used = stats["primes_used"]
    if len(primes) <= 30:
        primes_str = "، ".join(fa_num(p) for p in primes)
    else:
        primes_str = "، ".join(fa_num(p) for p in primes[:30]) + f" ... (و {fa_num(len(primes) - 30)} عدد دیگر)"
    multipliers_str = "\n".join(fa_num(p) for p in primes_used)
    return (
        f"🔢 نتیجهٔ غربال\n\nمحدوده:\n{format_range(stats['range_start'], stats['range_end'])}\n\n"
        f"جذر تقریبی:\n{fa_num(stats['sqrt_limit'])}\n\nاعداد اول:\n{primes_str}\n\n"
        f"تعداد اعداد اول:\n{fa_num(stats['primes_count'])}\n\nتعداد اعداد خط‌خورده:\n{fa_num(stats['crossed_count'])}\n\n"
        f"مضرب‌های آزمایش‌شده:\n{multipliers_str}"
    )

def format_table_text(result: SieveResult) -> str:
    max_num = max(result.numbers) if result.numbers else 1
    cell_width = max(len(str(max_num)) + 3, 6)
    total = len(result.numbers)
    cols = 5 if total <= 20 else 10
    lines, row = [], []
    for i, n in enumerate(result.numbers, start=1):
        status = result.status.get(n, "prime")
        cell = f"🟢{fa_num(n)}" if status == "prime" else f"❌{fa_num(n)}"
        row.append(cell.ljust(cell_width))
        if i % cols == 0:
            lines.append("".join(row)); row = []
    if row: lines.append("".join(row))
    table = "\n".join(lines)
    return f"📋 جدول غربال ({format_range(result.start, result.end)})\n🟢 = اول    ❌ = خط‌خورده\n\n```\n{table}\n```"

def format_stages_text(result: SieveResult) -> str:
    lines = ["📋 مراحل غربال:\n"]
    if 1 in result.status and result.status.get(1) == "crossed":
        lines.append("مرحلهٔ ۰ — خط زدن ۱:\n  ❌ عدد ۱ خط خورد (نه اول است، نه مرکب)\n")
    for stage in result.stages:
        p, count, crossed = stage["p"], stage["crossed_count"], stage["crossed"]
        if count == 0:
            lines.append(f"مرحلهٔ {fa_num(stage['number'])} — با {fa_num(p)}:\n  هیچ عدد جدیدی خط نخورد.\n")
        else:
            sample = crossed[:10]
            sample_str = "، ".join(fa_num(x) for x in sample)
            if count > 10: sample_str += f"، ... (و {fa_num(count - 10)} عدد دیگر)"
            lines.append(f"مرحلهٔ {fa_num(stage['number'])} — با {fa_num(p)}:\n  {fa_num(count)} عدد خط خورد: {sample_str}\n")
    return "\n".join(lines)

def format_multipliers_text(result: SieveResult) -> str:
    lines = ["✖️ مضرب‌های آزمایش‌شده:\n"]
    for stage in result.stages:
        p, count, crossed = stage["p"], stage["crossed_count"], stage["crossed"]
        if not crossed: lines.append(f"🔹 {fa_num(p)}: (هیچ عدد جدیدی)"); continue
        sample = crossed[:20]
        sample_str = "، ".join(fa_num(x) for x in sample)
        if count > 20: sample_str += f"، ... (و {fa_num(count - 20
