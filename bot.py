from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
from collections import Counter
import os

TOKEN = os.getenv("8662066724:AAEcM3Vw7ApJCkLFoIxCAbpGr94m-qXMV6A")

async def process_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    lines = [line.strip() for line in text.strip().split("\n") if line.strip()]
    line_count = Counter(lines)

    unique_lines = list(dict.fromkeys(lines))
    cleaned_text = "\n".join(unique_lines)

    duplicates_list = [f"{line}  ×{count}" 
                       for line, count in line_count.items() if count > 1]

    if duplicates_list:
        duplicate_section = "\n\n========== DUPLICATES ==========\n\n" + "\n".join(duplicates_list)
        final_output = cleaned_text + duplicate_section
    else:
        final_output = cleaned_text

    await update.message.reply_text(final_output)

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, process_text))

app.run_polling()