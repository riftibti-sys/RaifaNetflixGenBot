import time
import telebot
from telebot import types

TOKEN ='8903106756:AAGHF0eHwhQxClxr31WWqtUa3AN5xLP9ZEo'
bot = telebot.TeleBot(TOKEN)

# আলাদা আলাদা ডিভাইসের জন্য টোকেন বা লিংকের স্টক
pc_stock = [
    "https://www.netflix.com/unsupported?nftoken=PC_Token_Link_1_Here",
    "https://www.netflix.com/unsupported?nftoken=PC_Token_Link_2_Here"
]

phone_stock = [
    "https://www.netflix.com/unsupported?nftoken=BgiQvuvcAxLCAfDCKgxqrww9z8FfhCDLleCfbOFyBRaUOywVT/K9J0d2aLTqAmO10MVg5pFOf0SJaeW49VL72cYrBifVeanSfA3UXL7p6KvrfWUSH4rdUC6odtvKgaunJP/vjospuBwOGIo9myMDLxr/0UmXMrtXmWC+hNVpUYgztYaw7l+8lxtBUFzp3vE9A7hBDl8SkMK2vDK2c6mPNQfUYndDVd77oyYjziX1nPrcui9Q5+73RuErNPuCvltGaBPL+gLs8mbyRIdkGAYiDgoMjyGGlDgiyROHgtnA",
    "https://www.netflix.com/unsupported?nftoken=BgiQvuvcAxLCAYXHC+sC02Wr+BC5Q5dFOQWdXLP7Llm+48ALW43Cii0S8i9cT7Fmrbh0GD1HAj61DtVSvW6IVU++DL3Cp+ulBOuSooRNA8eTc+MTJe9Q6zEcgDLk0RFG43uj6rZWqj+47IyszCJ25GOiFIerSWls05y9jYMgkjrdBLmRSC/8j8Tzyorj3hMufqDNz9FcD04Q9tx8Y1gHqE34Yws9jbHeZF9mkaIT8Oml3Q3Z8Auab7NQ4Qt4gD/QmXiyvEZrvC9ET5qbGAYiDgoMFlpU3dEeriziWwzP"
]

tv_stock = [
    "https://www.netflix.com/unsupported?nftoken=TV_Token_Link_1_Here"
]

user_cooldown = {}
COOLDOWN_TIME = 60  # ১ মিনিট কুল-ডাউন

# /start কমান্ড দিলে প্রফেশনাল ড্যাশবোর্ড দেখাবে
@bot.message_handler(commands=['start'])
def send_welcome(message):
    user_name = message.from_user.first_name
    
    # স্টকে মোট কয়টি আইটেম আছে তার হিসাব
    total_vault = len(pc_stock) + len(phone_stock) + len(tv_stock)
    
    welcome_text = (
        f"👋 Hey {user_name}!\n\n"
        f"🎬 **Netflix Login LINKS Bot**\n\n"
        f"💻 Use `/pc` for PC login link\n"
        f"📱 Use `/phone` for mobile login link\n"
        f"📺 Use `/tv` for TV login link\n"
        f"🍪 Cookies in vault: {total_vault}\n\n"
        f"👇 নিচের মেনু বাটন থেকে আপনার পছন্দমতো অপশন বেছে নিন!"
    )
    
    bot.send_message(message.chat.id, welcome_text, parse_mode="Markdown")

# PC এর জন্য কমান্ড
@bot.message_handler(commands=['pc'])
def get_pc(message):
    handle_generation(message, pc_stock, "PC")

# Phone এর জন্য কমান্ড
@bot.message_handler(commands=['phone'])
def get_phone(message):
    handle_generation(message, phone_stock, "Mobile")

# TV এর জন্য কমান্ড
@bot.message_handler(commands=['tv'])
def get_tv(message):
    handle_generation(message, tv_stock, "TV")

# জেনারেট করার কমন ফাংশন (কুল-ডাউন ও লুপ সহ)
def handle_generation(message, stock_list, device_name):
    user_id = message.from_user.id
    current_time = time.time()
    
    if user_id in user_cooldown:
        elapsed_time = current_time - user_cooldown[user_id]
        if elapsed_time < COOLDOWN_TIME:
            remaining = int(COOLDOWN_TIME - elapsed_time)
            bot.reply_to(message, f"⚠️ একটু অপেক্ষা করুন! আরও {remaining} সেকেন্ড পর আবার জেনারেট করতে পারবেন।")
            return

    if len(stock_list) > 0:
        user_cooldown[user_id] = current_time
        token = stock_list.pop(0)
        stock_list.append(token) # আনলিমিটেড রাখার জন্য আবার লিস্টের পেছনে যোগ হবে
        
        response_text = (
            f"✅ আপনার **{device_name}** এর Netflix টোকেন সফলভাবে জেনারেট হয়েছে:\n\n"
            f"`{token}`\n\n"
            f"⏳ পরবর্তী জেনারেটের জন্য ১ মিনিট অপেক্ষা করুন।"
        )
        bot.reply_to(message, response_text, parse_mode="Markdown")
    else:
        bot.reply_to(message, f"দুঃখিত, বর্তমানে {device_name}-এর কোনো স্টক নেই।")

print("Professional Multi-Device Bot is running...")
bot.infinity_polling()