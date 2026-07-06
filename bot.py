import telebot

# 1. ቶከንህን እዚህ አስገባ (በጥቅስ ምልክቶች "" ውስጥ መሆኑን አትዘንጋ)
BOT_TOKEN = "8876430254:AAHxv9fjiWCCNIhA9LYmUhnrDA5gjXctUXw" 
bot = telebot.TeleBot(BOT_TOKEN)

# 2. ከ @GetIDs Bot ያገኘኸውን የራስህን የግል የቴሌግራም ID እዚህ አስገባ (በቁጥር ብቻ)
MY_PRIVATE_ID = 7658848199 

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
    
    # መረጃው ተሰብስቦ ለአንተ የሚላከው ቅርጽ ይሄ ነው
    summary = (
        "🔔 **አዲስ ትዕዛዝ መጥቷል!**\n\n"
        f"👤 ስም፦ {name}\n"
        f"📞 ስልክ፦ {phone}\n"
        f"🌾 ትዕዛዝ፦ {product}"
    )
    
    try:
        # ይህ መስመር ትዕዛዙን በቀጥታ ወደ አንተ የግል ቻት ይልካል
        bot.send_message(MY_PRIVATE_ID, summary)
        
        # ለደንበኛው የማረጋገጫ መልእክት ይልካል
        bot.reply_to(message, "ትዕዛዝዎ በተሳካ ሁኔታ ተልኳል፣ እናመሰግናለን!")
    except Exception as e:
        print(f"Error: {e}")
        bot.reply_to(message, "ይቅርታ፣ ትዕዛዝ መላክ አልተቻለም። እባክዎ እንደገና ይሞክሩ።")

print("ስለናት ባልትና ቦት ስራ ጀምሯል! ትዕዛዝ ለመቀበል ዝግጁ ነው...")
# ይህ ቦቱ ሳይቋረጥ ሁልጊዜ መልእክት እንዲጠብቅ ያደርገዋል
bot.infinity_polling()