import telebot
from telebot import types

# --- البيانات المستخرجة من صورك ---
API_TOKEN = "8245036232:AAGknaFjF3OSD0J-1nPdrjhEFFcCbOrZf9I"
bot = telebot.TeleBot(API_TOKEN)

# معرف الملف (FILE_ID)
FILE_ID = "BQACAgQAAxkBAAIBKWI_0QRkm5Ke00rlYYHP_sBRII_gAAJxHQACiLT4U1uDb1lbZIjVOAQ"

# الروابط (ستكون مدمجة داخل الأزرار فقط)
SUPPORT_LINK = "https://t.me/+IBWHy9Ck_n42NTM8"
PACKAGE_LINK = "https://t.me/gamerstoreys/5"

# كلمات السر
PASS_SAFE_ZONE = "(010203)"
PASS_PACKAGE = "https://t.me/c/3359637572/86"

# --- دالة القائمة الرئيسية ---
def main_menu(lang='ar'):
    markup = types.InlineKeyboardMarkup(row_width=2)
    if lang == 'ar':
        btn1 = types.InlineKeyboardButton("🔐 المستودع الآمن", callback_data="safe_zone")
        btn2 = types.InlineKeyboardButton("📦 الباقة الكاملة", callback_data="package_full")
        btn3 = types.InlineKeyboardButton("🛠 الدعم الفني", url=SUPPORT_LINK)
        btn4 = types.InlineKeyboardButton("📊 الإحصائيات", callback_data="stats")
        btn5 = types.InlineKeyboardButton("🌐 English", callback_data="lang_en")
    else:
        btn1 = types.InlineKeyboardButton("🔐 Safe Zone", callback_data="safe_zone")
        btn2 = types.InlineKeyboardButton("📦 Package Full", callback_data="package_full")
        btn3 = types.InlineKeyboardButton("🛠 Support", url=SUPPORT_LINK)
        btn4 = types.InlineKeyboardButton("📊 Stats", callback_data="stats")
        btn5 = types.InlineKeyboardButton("🌐 العربية", callback_data="lang_ar")
    
    markup.add(btn1, btn2, btn3, btn4, btn5)
    return markup

# --- دالة الترحيب (تنظيف الواجهة وحذف المؤشرات) ---
@bot.message_handler(commands=['start'])
def start(message):
    # حذف أي قوائم سفلية قديمة (المؤشرات الزرقاء)
    remove_markup = types.ReplyKeyboardRemove()
    bot.send_message(message.chat.id, "Welcome to channel | مرحباً بك", reply_markup=remove_markup)
    
    # إرسال القائمة الرئيسية بالأزرار المدمجة
    bot.send_message(message.chat.id, "اختر من القائمة أدناه:", reply_markup=main_menu('ar'))

# --- معالجة الأزرار ---
@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    # تغيير اللغة
    if call.data == "lang_ar":
        bot.edit_message_text("مرحباً بك في نظام DARK", call.message.chat.id, call.message.message_id, reply_markup=main_menu('ar'))
    elif call.data == "lang_en":
        bot.edit_message_text("Welcome to DARK System", call.message.chat.id, call.message.message_id, reply_markup=main_menu('en'))
    
    # زر الرجوع
    elif call.data == "back":
        bot.edit_message_text("القائمة الرئيسية | Main Menu", call.message.chat.id, call.message.message_id, reply_markup=main_menu('ar'))

    # قسم المستودع الآمن
    elif call.data == "safe_zone":
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("🔙 Back / رجوع", callback_data="back"))
        caption = f"📂 Safe Zone Access\n\n🔑 Password: {PASS_SAFE_ZONE}"
        bot.send_document(call.message.chat.id, FILE_ID, caption=caption, reply_markup=markup, parse_mode="Markdown")

    # قسم الباقة الكاملة (روابط مدمجة)
    elif call.data == "package_full":
        markup = types.InlineKeyboardMarkup()
        # الرابط مدمج هنا ولن يظهر في المحادثة
        btn_open = types.InlineKeyboardButton("🔗 Open Package / فتح الباقة", url=PACKAGE_LINK)
        btn_back = types.InlineKeyboardButton("🔙 Back / رجوع", callback_data="back")
        markup.add(btn_open, btn_back)
        
        msg = f"📦 Package Full Hub\n\n🔑 Password: {PASS_PACKAGE}\n\n*الرابط مدمج في الزر أدناه*"
        bot.edit_message_text(msg, call.message.chat.id, call.message.message_id, reply_markup=markup, parse_mode="Markdown")

    # الإحصائيات
    elif call.data == "stats":
        bot.answer_callback_query(call.id, "📊 Status: Online 24/7\nProtected by DARK", show_alert=True)

# تشغيل البوت
print("--- DARK BOT IS RUNNING ---")
bot.polling(none_stop=True)