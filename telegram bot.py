import requests
import logging

TOKEN = "8403270113:AAHlkblL9jOGRuWPQFg7TZpqDGUHFLlcLwo"  # <--- YAHAN DALNA HAI
BASE_API_URL = "https://your-vercel-app.vercel.app/like"  # Aapki deployed API ka URL

from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎮 Player Like Bot\n\n"
        "Use: /like <uid> <region>\n"
        "Example: /like 1234567890 IN"
    )

async def like_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    args = context.args
    if len(args) != 2:
        await update.message.reply_text("❌ Usage: /like <uid> <region>")
        return

    uid, region = args[0], args[1]

    try:
        resp = requests.get(BASE_API_URL, params={"uid": uid, "region": region}, timeout=10)
        data = resp.json()

        if resp.status_code != 200 or "error" in data:
            await update.message.reply_text(f"❌ Error: {data.get('error', 'Unknown')}")
            return

        msg = (
            f"✅ Liked {data['name']} (UID: {data['uid']})\n"
            f"❤️ Like before: {data['like']['before']}\n"
            f"➕ Gave: +{data['like']['Give']}\n"
            f"🔥 New total: {data['like']['after']}"
        )
        await update.message.reply_text(msg)

    except Exception as e:
        await update.message.reply_text(f"⚠️ API call failed: {str(e)}")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("like", like_command))
    print("🤖 Bot running...")
    app.run_polling()

if __name__ == "__main__":
    main()