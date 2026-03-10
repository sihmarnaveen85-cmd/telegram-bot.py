from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes

TOKEN = "8754736051:AAFFHKgzmLNEQt0nql7_d4JM-8hfL2qlYSY"
ADMIN_ID = 5952796219

courses = {
"1": ("🔥 TANGO SOUTH PREMIUM – ₹399","https://t.me/+ipFB7k304c05M2Fl"),
"2": ("☺️ INDIAN TANGO VIDEOS – ₹349","https://t.me/+bkZKZB1wyZs4MmVk"),
"3": ("⭐ TANGO SUPER MODEL – ₹399","https://t.me/+rhUJrrwg5j83MjNl"),
"4": ("🤩 STRIPCHAT VIDEOS – ₹249","https://t.me/+lb9kA787HBEwOWVl"),
"5": ("💥 DESI LEKED – ₹259","https://t.me/+kd500EYqQygwZTBl"),
"6": ("🔥 CHAMET EXCLUSIVE – ₹279","https://t.me/+YTVH0TLALb5lNjQ1"),
"7": ("🎬 TAMIL – ₹399","https://t.me/+3l12d-IA725lNTFl")
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    keyboard = [
        [InlineKeyboardButton("👀 View Demo", callback_data="demo")],
        [InlineKeyboardButton("💎 Get Membership", callback_data="membership")],
        [InlineKeyboardButton("ℹ️ How To Get", callback_data="how")],
        [InlineKeyboardButton("📞 Contact Owner 1", url="https://t.me/DMtango5")],
        [InlineKeyboardButton("📞 Contact Owner 2", url="https://t.me/DMtango5")]
    ]

    text = """
❤️ TANGO SPECIAL ❤️

1 -- 🔥 TANGO SOUTH PREMIUM – ₹399
2 -- ☺️ INDIAN TANGO VIDEOS – ₹349
3 -- ⭐ TANGO SUPER MODEL – ₹399
4 -- 🤩 STRIPCHAT VIDEOS – ₹249
5 -- 💥 DESI LEKED – ₹259
6 -- 🔥 CHAMET EXCLUSIVE – ₹279
7 -- 🎬 TAMIL – ₹399

#NOTE 🔞
OFFER PRICE – LIFETIME

All 12 Groups – ₹1499
(20k+ videos)
"""

    await update.message.reply_photo(
        photo=open("start.jpg","rb"),
        caption=text,
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query
    await query.answer()

    if query.data == "demo":
        await query.message.reply_text(
            "Demo Group 👇\nhttps://t.me/+_Fpzxu49MEYwNDk1"
        )

    elif query.data == "membership":

        keyboard = []

        for key,value in courses.items():
            keyboard.append([InlineKeyboardButton(value[0], callback_data=key)])

        await query.message.reply_text(
            "Choose Course 👇",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    elif query.data in courses:

        context.user_data["course"] = courses[query.data]

        await query.message.reply_photo(
            photo=open("scanner.jpg","rb"),
            caption="Pay using scanner and send payment screenshot."
        )


async def screenshot(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if "course" in context.user_data:

        course = context.user_data["course"][0]
        link = context.user_data["course"][1]

        await context.bot.send_message(
            chat_id=ADMIN_ID,
            text=f"New Payment Request\nCourse: {course}\nUser: @{update.message.from_user.username}"
        )

        await context.bot.forward_message(
            chat_id=ADMIN_ID,
            from_chat_id=update.message.chat_id,
            message_id=update.message.message_id
        )

        context.user_data["link"] = link

        await update.message.reply_text(
            "Screenshot received. Wait for admin approval."
        )


app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(buttons))
app.add_handler(MessageHandler(filters.PHOTO, screenshot))

app.run_polling()