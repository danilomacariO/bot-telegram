import re
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

TOKEN = "8196627970:AAGnlkwumda5_5TlSWICDZRmudvLFWJEB6A"
LINK_MODELO = "https://ads.vupi.bet.br/qpdwm85y?aposta="

async def responder(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = update.message.text

    match = re.search(r"shareCode=([A-Za-z0-9]+)", texto)

    if match:
        codigo = match.group(1)
        await update.message.reply_text(LINK_MODELO + codigo)
    else:
        await update.message.reply_text("Nao achei codigo")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, responder))

print("BOT LIGADO")
app.run_polling()
