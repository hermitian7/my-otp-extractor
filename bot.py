import re
import os
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

# The bot will safely pull your secret token from Render's hidden settings
BOT_TOKEN = os.environ.get("TELEGRAM_TOKEN")

async def extract_code(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    
    # Searches for a pattern of 3 digits, an optional space, and 3 digits
    match = re.search(r'\b\d{3}\s?\d{3}\b', user_text)
    
    if match:
        # Removes spaces (e.g., turning "306 789" into "306789")
        clean_code = match.group(0).replace(" ", "")
        
        # Replies with ONLY the code for instant one-click copying
        await update.message.reply_text(clean_code)

def main():
    if not BOT_TOKEN:
        print("Error: TELEGRAM_TOKEN variable is missing!")
        return
        
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, extract_code))
    print("Bot is successfully running in the cloud...")
    app.run_polling()

if __name__ == '__main__':
    main()
