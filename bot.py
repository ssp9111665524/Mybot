from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# --- CONFIG ---
APPS = {
    "Fake PhonePay Sound+Msg Working": {"price": "₹200", "file": "app1.apk"},
    "Fake GPay Sound Box Working": {"price": "₹200", "file": "app2.apk"},
    "Fake Paytm Sound Box Working": {"price": "₹200", "file": "app3.apk"},
    "Fake FamPay Sound Box Working": {"price": "₹200", "file": "app4.apk"},
}

# --- START ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[app] for app in APPS.keys()]
    await update.message.reply_text(
        "👋 Welcome! Choose an app to buy:",
        reply_markup=ReplyKeyboardMarkup(keyboard, one_time_keyboard=True, resize_keyboard=True)
    )

# --- APP SELECTION ---
async def handle_choice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    choice = update.message.text
    if choice in APPS:
        app = APPS[choice]
        context.user_data["selected_app"] = choice  # save user choice
        # Price details
        await update.message.reply_text(
            f"✅ {choice}\n💰 Price: {app['price']}\n\nScan the QR below to pay 👇"
        )
        # Send QR image
        await update.message.reply_photo(
            photo=open("qr.png", "rb"),
            caption="⚡ Payment ke baad apna screenshot bhej do."
        )

# --- PAYMENT SCREENSHOT ---
async def handle_screenshot(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.photo:
        choice = context.user_data.get("selected_app")
        if choice:
            app = APPS[choice]
            await update.message.reply_text("✅ Payment verified!\n📥 Download your app:")
            await update.message.reply_document(open(app["file"], "rb"))
        else:
            await update.message.reply_text("⚠️ Pehle app choose karo /start se.")

# --- MAIN ---
def main():
    TOKEN = "7309263243:AAGjPFeREPToGgjZTKu2e-HyWhE8hvyB2sU"  # <-- BotFather se mila token paste karo
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_choice))
    app.add_handler(MessageHandler(filters.PHOTO, handle_screenshot))

    print("🤖 Bot running 24x7...")
    app.run_polling()

if __name__ == "__main__":
    main()