from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)
import os

BOT_TOKEN = os.getenv("BOT_TOKEN")  # من المتغيرات البيئية

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🧪 نكهات المونشاين", callback_data="flavors")],
        [InlineKeyboardButton("🌿 مواقع المكونات", callback_data="plants")],
        [InlineKeyboardButton("💰 خطة الربح السريع", callback_data="profit")],
        [InlineKeyboardButton("📈 نصائح التلفيل", callback_data="tips")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "🔥 حيّاك يا بطل المونشاير!

ببوت ماغي الخاص بوظيفة المونشاينر 😍

هذا البوت خاص بقروب:
@Red_Dead_ii_Online

مستعد تجهز مشروبك وتكسر السوق؟
هنا بتحصل:
✅ أقوى نكهات
✅ أسرع طرق تلفيل
✅ مواقع النباتات
✅ خطة ربح 100%

انطلق واختر الي تبيه ⬇️",
        reply_markup=reply_markup
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    responses = {
        "flavors": "🧪 نكهات المونشاين:

• Apple Berry Crumb
• Tropical Punch
• Evergreen
• Wild Cider
• Spiced Island

كل وصفة تحتاج 3 مكونات.",
        "plants": "🌿 مواقع المكونات:

• زهرة الفانيلا – Bayou Nwa
• النعناع البري – Heartlands
• عنب بري ذهبي – Kamassa River
• نعناع التوت – Roanoke Ridge
• عنب دائم الخضرة – جنوب Lagras

📍 روابط:
https://jeanropke.github.io/RDOMap/?q=Vanilla+Flower
https://jeanropke.github.io/RDOMap/?q=Wild+Mint
https://jeanropke.github.io/RDOMap/?q=Golden+Currant",
        "profit": "💰 خطة الربح السريع:

1️⃣ وصفة نادرة + مونشاين قوي
2️⃣ لا تكسر القوارير
3️⃣ نفذ Bootleg قبل التوصيل
4️⃣ استخدم Tropical Punch

⏱️ الإنتاج: 60 دقيقة
💵 الربح: ~$247",
        "tips": "📈 نصائح للتلفيل:

✅ خلك دايم مشغّل دفعة
✅ مهام Maggie تعطي XP
✅ استخدم نكهات نادرة
✅ توصيل نظيف = 600–850 XP"
    }

    back_button = InlineKeyboardMarkup([
        [InlineKeyboardButton("🔙 الرجوع للقائمة", callback_data="back_to_menu")]
    ])

    if query.data == "back_to_menu":
        await start(update, context)
    else:
        await query.edit_message_text(text=responses[query.data], reply_markup=back_button)

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button_handler))
app.run_polling()