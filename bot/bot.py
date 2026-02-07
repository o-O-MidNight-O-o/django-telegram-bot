import os
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent  # repo root
load_dotenv(BASE_DIR / ".env")

# Retrieve the bot token from environment variables
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
if not TELEGRAM_TOKEN:
    raise RuntimeError("Missing TELEGRAM_TOKEN. Create a .env file based on .env.example")

# Start command with options directly
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    # Define the reply keyboard options
    keyboard = [
        ["Italia Universities", "Migration Tips"],
        ["About the Bot", "Contact Us"]
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, one_time_keyboard=True, resize_keyboard=True)

    # Send the message with the options right away
    await update.message.reply_text(
        "Hello! Welcome to the Migration Bot. Please choose an option:",
        reply_markup=reply_markup
    )

# Handle different button presses
async def handle_italia_universities(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("Here are some universities in Italy:\n1. University of Bologna\n2. University of Milan\n...")

async def handle_migration_tips(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("Here are some useful migration tips...\n...")

async def handle_about_bot(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("This bot provides information and support for migration.")

async def handle_contact_us(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("Contact us at: contact@example.com")

# Main function to start the bot
def main():
    application = Application.builder().token(TELEGRAM_TOKEN).build()

    # Register handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.Text("Italia Universities"), handle_italia_universities))
    application.add_handler(MessageHandler(filters.Text("Migration Tips"), handle_migration_tips))
    application.add_handler(MessageHandler(filters.Text("About the Bot"), handle_about_bot))
    application.add_handler(MessageHandler(filters.Text("Contact Us"), handle_contact_us))

    # Run the bot
    application.run_polling()

if __name__ == '__main__':
    main()
