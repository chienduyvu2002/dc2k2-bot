import os
import threading
from datetime import datetime
from flask import Flask
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.environ.get("TOKEN")

keepalive = Flask(__name__)

@keepalive.route("/")
def home():
    return "Bot DC2k2 dang song 24/7!"

def chay_web():
    port = int(os.environ.get("PORT", 8000))
    keepalive.run(host="0.0.0.0", port=port)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("✅ Bot đang sống! Gõ /baocao để lấy báo cáo.")

async def baocao(update: Update, context: ContextTypes.DEFAULT_TYPE):
    now = datetime.now()
    ngay = f"{now.day}/{now.month}"

    text = f"""{ngay} DC2k2

✅ Số B Tổng : 

✅ Số B khách mới ra trong tháng: 


✅ số Khách TT 
🔸số B THANH TOÁN 10 VÒNG 1: 



🔸H số B TT Vòng 1: 

🔸H số B TT Vòng 2 trở lên: 





✅ Mời số khách VL

🔸H số B VL Vòng 2 THANH TOÁN 10 V1

🔸H số B VL Vòng 2

🔸H số B VL Vòng 3 trở lên

✅ Mời số khách vay thêm

🔸H Số B Vay thêm : 

✅ NX1: 

🔸NX2: 
🔸NX3 : 
🔸NX4
🔸NX5 TRỞ NÊN 
✅ PHẠT báo cáo này giữu nguyên DC2k2"""

    await update.message.reply_text(text)

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("baocao", baocao))

threading.Thread(target=chay_web, daemon=True).start()

print("Bot dang chay 24/7!")
app.run_polling()
