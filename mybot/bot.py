import json
import telebot

BOT_TOKEN = "8152319822:AAGcl-piQk3iTp1nMgYrlAlmuxkPT1fPs4A"
ADMIN_ID = 8452935714

bot = telebot.TeleBot(BOT_TOKEN)

# Balanslarni saqlash
DB_FILE = "database.json"

def load_db():
    try:
        with open(DB_FILE, "r") as f:
            return json.load(f)
    except:
        return {}

def save_db(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)

def get_balance(user_id):
    db = load_db()
    return db.get(str(user_id), 0)

def add_balance(user_id, amount):
    db = load_db()
    db[str(user_id)] = db.get(str(user_id), 0) + amount
    save_db(db)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Salom! Bu bot orqali sizning Money balansingizni boshqarishingiz mumkin.")

@bot.message_handler(commands=['balance'])
def balance(message):
    bal = get_balance(message.from_user.id)
    bot.reply_to(message, f"Sizning balansingiz: 💰 {bal} Money")

@bot.message_handler(commands=['add'])
def add(message):
    if message.from_user.id != ADMIN_ID:
        bot.reply_to(message, "❌ Siz admin emassiz!")
        return
    try:
        _, user_id, amount = message.text.split()
        user_id = int(user_id)
        amount = int(amount)
        add_balance(user_id, amount)
        bot.reply_to(message, f"✅ {user_id} foydalanuvchisiga {amount} Money qo'shildi.")
    except:
        bot.reply_to(message, "❌ Foydalanish: /add user_id amount")

print("Bot ishlayapti...")
bot.infinity_polling()
