import os
from datetime import datetime
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.environ.get("TOKEN")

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
✅ PHẠT"""

    await update.message.reply_text(text)

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("baocao", baocao))

print("Bot dang chay 24/7!")
app.run_polling()