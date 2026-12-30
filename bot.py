import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from flask import Flask
import threading
import requests

# ⚠️ توکن ربات جدید (از BotFather)
TOKEN = '9020437664:AAF37MU94jpjiwKhoNTZt2Wggmd3FOk87Io'
# ⚠️ کلید Groq از Environment Variable خونده می‌شه (نه توی کد)
GROQ_API_KEY = os.environ.get('GROQ_API_KEY')

# 📚 خواندن لغات از data.py
from data import TOEFL_WORDS

bot = telebot.TeleBot(TOKEN)

app = Flask(__name__)

@app.route('/')
def home():
    return "TOEFL 1100 + AI Bot is running!"

def run_flask():
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

# ==========================================================
# 🤖 هوش مصنوعی پیشرفته (Groq)
# ==========================================================
def ask_ai(question):
    try:
        url = "https://api.groq.com/openai/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        }
        system_prompt = (
            "You are a helpful, knowledgeable, and friendly AI assistant. "
            "Always answer in Persian if the user writes in Persian, otherwise answer in English. "
            "IMPORTANT: Do NOT use Markdown formatting. "
            "Write plain text only, using simple line breaks and numbered lists."
        )
        payload = {
            "model": "openai/gpt-oss-120b",
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": question}
            ],
            "temperature": 0.7,
            "max_tokens": 800
        }
        res = requests.post(url, headers=headers, json=payload, timeout=30)
        data = res.json()
        if "choices" in data and data["choices"]:
            return data["choices"][0]["message"]["content"].strip()
        return "❌ متاسفانه الان نمی‌تونم جواب بدم."
    except Exception:
        return "❌ خطا در ارتباط با هوش مصنوعی."

# ==========================================================
# 🎛 منوها
# ==========================================================
def main_menu():
    kb = InlineKeyboardMarkup(row_width=2)
    kb.add(
        InlineKeyboardButton("📚 لغات ۱۱۰۰", callback_data="toefl_menu"),
        InlineKeyboardButton("🤖 پرسش از هوش مصنوعی", callback_data="ai_mode")
    )
    kb.add(InlineKeyboardButton("ℹ️ راهنما", callback_data="help_msg"))
    return kb

def toefl_menu():
    kb = InlineKeyboardMarkup(row_width=4)
    for ch in sorted(TOEFL_WORDS.keys()):
        kb.add(InlineKeyboardButton(f"درس {ch}", callback_data=f"T_{ch}"))
    kb.add(InlineKeyboardButton("🔙 بازگشت", callback_data="back_main"))
    return kb

def word_menu(ch, idx):
    kb = InlineKeyboardMarkup(row_width=3)
    kb.add(
        InlineKeyboardButton("⬅️ قبلی", callback_data=f"W_{ch}_{max(0, idx-1)}"),
        InlineKeyboardButton(f"{idx+1}/{len(TOEFL_WORDS[ch]['words'])}", callback_data="noop"),
        InlineKeyboardButton("➡️ بعدی", callback_data=f"W_{ch}_{min(len(TOEFL_WORDS[ch]['words'])-1, idx+1)}")
    )
    kb.add(
        InlineKeyboardButton("🔑 دیدن معنی لغت", callback_data=f"A_{ch}_{idx}"),
        InlineKeyboardButton("📖 دیدن معنی جمله‌ها", callback_data=f"S_{ch}_{idx}")
    )
    kb.add(InlineKeyboardButton("🔙 بازگشت", callback_data="toefl_menu"))
    return kb

# ==========================================================
# 📌 تابع کمکی برای ویرایش پیام (با نادیده گرفتن خطای not modified)
# ==========================================================
def safe_edit(chat_id, message_id, text, reply_markup=None, parse_mode=None):
    try:
        bot.edit_message_text(
            text,
            chat_id=chat_id,
            message_id=message_id,
            reply_markup=reply_markup,
            parse_mode=parse_mode
        )
    except Exception as e:
        if "message is not modified" in str(e):
            pass
        else:
            print(f"Edit error: {e}")

# ==========================================================
# 📌 هندلرها
# ==========================================================
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(
        message,
        "سلام! 👋\nبه ربات TOEFL 1100 + AI خوش اومدی.\n\n"
        "📚 لغات ضروری تافل رو یاد بگیر، یا\n"
        "🤖 هر سوالی داری از هوش مصنوعی بپرس!",
        reply_markup=main_menu()
    )

@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    data = call.data
    chat_id = call.message.chat.id
    msg_id = call.message.message_id

    if data == "noop":
        bot.answer_callback_query(call.id)
        return

    if data == "back_main":
        safe_edit(chat_id, msg_id, "منوی اصلی:", main_menu())
        return

    if data == "help_msg":
        safe_edit(chat_id, msg_id,
            "📚 راهنما:\n\n"
            "۱️⃣ «لغات 1100»: لغات ضروری تافل رو یاد بگیر.\n"
            "۲️⃣ «پرسش از هوش مصنوعی»: هر سوالی داری بپرس.\n\n"
            "در بخش لغات:\n"
            "• «🔑 دیدن معنی لغت»: معنی فارسی لغت رو نشون می‌ده.\n"
            "• «📖 دیدن معنی جمله‌ها»: ترجمه فارسی ۳ جمله رو نشون می‌ده.",
            main_menu()
        )
        bot.answer_callback_query(call.id)
        return

    if data == "toefl_menu":
        safe_edit(chat_id, msg_id, "یک درس رو انتخاب کن:", toefl_menu())
        bot.answer_callback_query(call.id)
        return

    if data == "ai_mode":
        safe_edit(chat_id, msg_id,
            "🤖 حالت هوش مصنوعی فعال شد!\n\n"
            "هر سوالی داری بپرس (فارسی یا انگلیسی):",
            InlineKeyboardMarkup().add(InlineKeyboardButton("🔙 بازگشت", callback_data="back_main"))
        )
        bot.answer_callback_query(call.id)
        return

    if data.startswith("T_"):
        ch = int(data.split("_")[1])
        if ch not in TOEFL_WORDS:
            bot.answer_callback_query(call.id, "این درس هنوز اضافه نشده.")
            return
        safe_edit(chat_id, msg_id,
            f"📘 {TOEFL_WORDS[ch]['title']} — یکی از لغات رو انتخاب کن:",
            word_menu(ch, 0)
        )
        bot.answer_callback_query(call.id)
        return

    if data.startswith("W_"):
        parts = data.split("_")
        ch = int(parts[1])
        idx = int(parts[2])
        item = TOEFL_WORDS[ch]["words"][idx]
        text = (
            f"🔹 لغت {idx+1} از {len(TOEFL_WORDS[ch]['words'])}: {item['word']}\n\n"
            f"📝 مثال‌ها:\n"
            f"1. {item['sentences'][0]}\n"
            f"2. {item['sentences'][1]}\n"
            f"3. {item['sentences'][2]}\n\n"
            f"🤔 معنی لغت چیه؟ «🔑 دیدن معنی لغت» رو بزن.\n"
            f"📖 برای دیدن معنی جمله‌ها، «📖 دیدن معنی جمله‌ها» رو بزن."
        )
        safe_edit(chat_id, msg_id, text, word_menu(ch, idx), 'Markdown')
        bot.answer_callback_query(call.id)
        return

    if data.startswith("A_"):
        parts = data.split("_")
        ch = int(parts[1])
        idx = int(parts[2])
        item = TOEFL_WORDS[ch]["words"][idx]
        text = (
            f"🔹 لغت: {item['word']}\n"
            f"🇮🇷 معنی: {item['meaning']}\n\n"
            f"📝 مثال‌ها:\n"
            f"1. {item['sentences'][0]}\n"
            f"2. {item['sentences'][1]}\n"
            f"3. {item['sentences'][2]}"
        )
        safe_edit(chat_id, msg_id, text, word_menu(ch, idx), 'Markdown')
        bot.answer_callback_query(call.id)
        return

    if data.startswith("S_"):
        parts = data.split("_")
        ch = int(parts[1])
        idx = int(parts[2])
        item = TOEFL_WORDS[ch]["words"][idx]
        q = f"Translate these three English sentences into Persian (فارسی): {item['sentences'][0]} | {item['sentences'][1]} | {item['sentences'][2]}"
        meaning = ask_ai(q)
        text = (
            f"🔹 لغت: {item['word']}\n"
            f"📖 معنی جمله‌ها:\n{meaning}"
        )
        safe_edit(chat_id, msg_id, text, word_menu(ch, idx))
        bot.answer_callback_query(call.id)
        return

# ==========================================================
# 🤖 هندلر پیام‌های متنی (هوش مصنوعی)
# ==========================================================
@bot.message_handler(func=lambda message: True)
def handle_ai(message):
    chat_id = message.chat.id
    text = message.text.strip()
    thinking_msg = bot.reply_to(message, "🤔 در حال فکر کردن...")
    response = ask_ai(text)
    bot.edit_message_text(response, chat_id=chat_id, message_id=thinking_msg.message_id)

if __name__ == "__main__":
    threading.Thread(target=run_flask).start()
    print("✅ ربات TOEFL 1100 + AI روشن شد!")
    bot.infinity_polling()
