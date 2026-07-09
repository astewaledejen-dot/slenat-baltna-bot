import os
import telebot
from flask import Flask
from threading import Thread

# --- ዌብ ሰርቨር ክፍል (Render እንዲረካ) ---
app = Flask('')

@app.route('/')
def home():
    return "Bot is running!"

def run():
    app.run(host='0.0.0.0', port=8080)

# --- የቦት ክፍል ---
# 1. ቶከኑን ከ Render Environment ይወስዳል (ምንም አይነት የጥቅስ ምልክት አያስፈልገውም)
BOT_TOKEN = os.environ.get('BOT_TOKEN') 

# 2. የራስህን ID እዚህ አስገባ
MY_PRIVATE_ID = 7658848199 

bot = telebot.TeleBot(BOT_TOKEN)

# --- የቦት ተግባራት (Handlers) ---
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "እንኳን ወደ ስለናት ባልትና በሰላም መጡ! ትዕዛዝ ለመጀመር /order ይጫኑ።")

@bot.message_handler(commands=['order'])
def start_order(message):
    msg = bot.reply_to(message, "እባክዎ ስምዎን ያስገቡሉኝ፦")
    bot.register_next_step_handler(msg, process_name_step)

def process_name_step(message):
    name = message.text
    msg = bot.reply_to(message, f"ደስ ብሎኛል {name}! አሁን ስልክ ቁጥርዎን ያስገቡሉኝ፦")
    bot.register_next_step_handler(msg, process_phone_step, name)

def process_phone_step(message, name):
    phone = message.text
    msg = bot.reply_to(message, "በጣም አሪፍ! አሁን የሚፈልጉትን ምርት ይጻፉ፦")
    bot.register_next_step_handler(msg, process_product_step, name, phone)

def process_product_step(message, name, phone):
    product = message.text
    summary = (
        "🔔 **አዲስ ትዕዛዝ መጥቷል!**\n\n"
        f"👤 ስም፦ {name}\n"
        f"📞 ስልክ፦ {phone}\n"
        f"🌾 ትዕዛዝ፦ {product}"
    )
    try:
        bot.send_message(MY_PRIVATE_ID, summary)
        bot.reply_to(message, "ትዕዛዝዎ በተሳካ ሁኔታ ተልኳል፣ እናመሰግናለን!")
    except Exception as e:
        bot.reply_to(message, "ይቅርታ፣ ትዕዛዝ መላክ አልተቻለም።")

# --- ማስጀመሪያ ---
if __name__ == '__main__':
    # ዌብ ሰርቨሩን ከጀርባ አስጀምረው
    t = Thread(target=run)
    t.start()
    # ቦቱን አስጀምረው
    bot.infinity_polling()
