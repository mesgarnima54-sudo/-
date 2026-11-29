import os
import telebot

TOKEN = os.environ.get("TOKEN")
bot = telebot.TeleBot(TOKEN)
OWNER_ID = 7399961742


@bot.message_handler(commands=["start"])
def send_welcome(message):
    if message.from_user.id == OWNER_ID:
        bot.reply_to(message, "ربات روشن است و آماده دریافت لینک‌ها.")


@bot.message_handler(func=lambda message: True)
def echo_all(message):
    if message.from_user.id == OWNER_ID:
        bot.reply_to(message, f"لینک ثبت شد: {message.text}")


bot.infinity_polling()
