import logging
import json
import uuid
from datetime import datetime
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes, MessageHandler, filters
import httpx
from config import BOT_TOKEN, PAYPING_MERCHANT, AMOUNTS, GATEWAYS
from logger import setup_logging, log_payment_attempt

# ذخیره اطلاعات پرداخت‌ها
payments_file = "payments.json"

def load_payments():
    try:
        with open(payments_file, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_payments(payments):
    with open(payments_file, 'w') as f:
        json.dump(payments, f, indent=2, ensure_ascii=False)

# تنظیمات لاگینگ پیشرفته
logger = setup_logging()

async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    """لاگ کردن خطاهای بات"""
    logger.error(f"خطای غیرمنتظره: {context.error}", exc_info=context.error)
    
    if isinstance(update, Update) and update.effective_message:
        await update.effective_message.reply_text(
            "❌ متأسفانه خطایی در بات رخ داد.\n"
            "تیم پشتیبانی مطلع شد. لطفاً کمی بعد دوباره تلاش کنید."
        )

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """شروع کار با بات و نمایش منوی اصلی"""
    if not update.message:
        return

    keyboard = [
        [InlineKeyboardButton("💰 شارژ ولت", callback_data="start_payment")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "سلام! 👋\n"
        "به بات پرداخت آسان خوش آمدید.\n"
        "برای شارژ ولت خود از طریق درگاه‌های پرداخت ایرانی، روی دکمه زیر کلیک کنید.",
        reply_markup=reply_markup
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """مدیریت کلیک روی دکمه‌ها"""
    query = update.callback_query
    await query.answer()
    
    if query.data == "start_payment":
        await show_amount_menu(query, context)
    elif query.data.startswith("amount_"):
        amount_key = query.data.split("_")[1]
        context.user_data["amount_key"] = amount_key
        context.user_data["amount"] = AMOUNTS[amount_key]
        await show_gateway_menu(query, context)
    elif query.data.startswith("gateway_"):
        gateway_key = query.data.split("_")[1]
        context.user_data["gateway"] = gateway_key
        await show_payment_summary(query, context)
    elif query.data == "confirm_payment":
        await process_payment(query, context)

async def show_amount_menu(query, context):
    """نمایش منوی انتخاب مبلغ"""
    keyboard = [
        [InlineKeyboardButton("۱۰۰,۰۰۰ تومان", callback_data="amount_100k")],
        [InlineKeyboardButton("۲۰۰,۰۰۰ تومان", callback_data="amount_200k")],
        [InlineKeyboardButton("۵۰۰,۰۰۰ تومان", callback_data="amount_500k")],
        [InlineKeyboardButton("۱,۰۰۰,۰۰۰ تومان", callback_data="amount_1m")],
        [InlineKeyboardButton("۲,۰۰۰,۰۰۰ تومان", callback_data="amount_2m")],
        [InlineKeyboardButton("🔙 بازگشت", callback_data="start_payment")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(
        "💰 لطفاً مبلغ مورد نظر برای شارژ ولت را انتخاب کنید:",
        reply_markup=reply_markup
    )

async def show_gateway_menu(query, context):
    """نمایش منوی انتخاب درگاه پرداخت"""
    keyboard = [
        [InlineKeyboardButton("PayPing", callback_data="gateway_payping")],
        [InlineKeyboardButton("ZarinPal", callback_data="gateway_zarinpal")],
        [InlineKeyboardButton("Shaparak", callback_data="gateway_shaparak")],
        [InlineKeyboardButton("🔙 بازگشت", callback_data="start_payment")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    amount = context.user_data["amount"]
    await query.edit_message_text(
        f"💳 مبلغ انتخابی: {amount:,} تومان\n"
        "لطفاً درگاه پرداخت مورد نظر را انتخاب کنید:",
        reply_markup=reply_markup
    )

async def show_payment_summary(query, context):
    """نمایش خلاصه پرداخت"""
    amount = context.user_data["amount"]
    gateway_key = context.user_data["gateway"]
    gateway_name = GATEWAYS[gateway_key]
    
    keyboard = [
        [InlineKeyboardButton("✅ پرداخت", callback_data="confirm_payment")],
        [InlineKeyboardButton("🔙 بازگشت", callback_data="start_payment")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    warning_message = (
        "⚠️ اخطار مهم:\n"
        "اگر VPN شما روشن است، لطفاً آن را خاموش کنید.\n"
        "اگر از پروکسی تلگرام استفاده می‌کنید مشکلی نیست.\n"
        "درگاه‌های پرداخت ایرانی با VPN کار نمی‌کنند.\n\n"
    )
    
    await query.edit_message_text(
        f"📋 خلاصه پرداخت:\n"
        f"💰 مبلغ: {amount:,} تومان\n"
        f"💳 درگاه پرداخت: {gateway_name}\n\n"
        f"{warning_message}"
        "برای ادامه و ورود به صفحه پرداخت، روی دکمه زیر کلیک کنید.",
        reply_markup=reply_markup
    )

async def process_payment(query, context):
    """پردازش پرداخت و اتصال به PayPing"""
    user = query.from_user
    amount = context.user_data["amount"]
    gateway_key = context.user_data["gateway"]
    
    # ایجاد شناسه یکتا برای پرداخت
    payment_id = str(uuid.uuid4())
    
    # ذخیره اطلاعات پرداخت
    payments = load_payments()
    payments[payment_id] = {
        "user_id": user.id,
        "username": user.username,
        "amount": amount,
        "gateway": gateway_key,
        "status": "pending",
        "created_at": datetime.now().isoformat()
    }
    save_payments(payments)
    
    # لاگ کردن تلاش برای پرداخت
    log_payment_attempt(user.id, user.username, amount, gateway_key, "attempt", payment_id)
    
    if gateway_key == "payping":
        try:
            # نمایش پیام در حال انتقال
            await query.edit_message_text(
                f"🔄 در حال ایجاد لینک پرداخت...\n"
                f"💰 مبلغ: {amount:,} تومان\n"
                f"💳 درگاه: PayPing\n\n"
                "لطفاً منتظر بمانید..."
            )
            
            # ایجاد پرداخت در PayPing
            pay_url = await create_payping_payment(payment_id, amount, user.id)
            
            if pay_url:
                # ایجاد دکمه مستقیم برای باز شدن در مرورگر داخلی تلگرام
                keyboard = [[InlineKeyboardButton("🔗 ورود به درگاه پرداخت", url=pay_url)]]
                reply_markup = InlineKeyboardMarkup(keyboard)
                
                warning_text = (
                    "⚠️ اخطار مهم - قبل از پرداخت حتماً بخوانید:\n\n"
                    "🔒 اگر VPN شما روشن است، لطفاً آن را خاموش کنید.\n"
                    "🌐 اگر از پروکسی تلگرام استفاده می‌کنید مشکلی نیست.\n"
                    "💳 درگاه‌های پرداخت ایرانی با VPN کار نمی‌کنند.\n\n"
                    "✅ برای تکمیل پرداخت روی دکمه زیر کلیک کنید:\n"
                    "💡 این پرداخت در مرورگر داخلی تلگرام باز خواهد شد."
                )
                
                await context.bot.send_message(
                    chat_id=user.id,
                    text=warning_text,
                    reply_markup=reply_markup
                )
                
                # لاگ کردن پرداخت موفق
                log_payment_attempt(user.id, user.username, amount, gateway_key, "success", payment_id)
            else:
                # اگر PayPing کار نکرد
                await context.bot.send_message(
                    chat_id=user.id,
                    text="❌ خطا در ایجاد لینک پرداخت PayPing.\n"
                         "ممکن است مشکلی در شبکه یا سرور PayPing وجود داشته باشد.\n"
                         "لطفاً چند دقیقه دیگر دوباره تلاش کنید."
                )
                
                # لاگ کردن خطای PayPing
                log_payment_attempt(user.id, user.username, amount, gateway_key, "failed", payment_id, "PayPing connection failed")
            
        except httpx.RequestError as e:
            logger.error(f"خطای اتصال به PayPing: {e}")
            log_payment_attempt(user.id, user.username, amount, gateway_key, "failed", payment_id, f"Connection error: {str(e)}")
            await context.bot.send_message(
                chat_id=user.id,
                text="❌ خطا در اتصال به درگاه پرداخت.\n"
                     "ممکن است مشکلی در شبکه یا سرور PayPing وجود داشته باشد.\n"
                     "لطفاً چند دقیقه دیگر دوباره تلاش کنید."
            )
        except Exception as e:
            logger.error(f"خطای کلی در پرداخت: {e}")
            log_payment_attempt(user.id, user.username, amount, gateway_key, "failed", payment_id, f"General error: {str(e)}")
            await context.bot.send_message(
                chat_id=user.id,
                text="❌ خطا در ایجاد پرداخت. لطفاً دوباره تلاش کنید."
            )
    else:
        # برای درگاه‌های دیگه پیام موقت
        await query.edit_message_text(
            f"🚧 درگاه {GATEWAYS[gateway_key]} به زودی فعال خواهد شد.\n"
            "در حال حاضر فقط PayPing فعال است."
        )

async def create_payping_payment(payment_id, amount, user_id):
    """ایجاد پرداخت در PayPing"""
    url = "https://api.payping.ir/v2/pay"
    headers = {
        "Authorization": f"Bearer {PAYPING_MERCHANT}",
        "Content-Type": "application/json",
        "Accept": "application/json"
    }
    
    data = {
        "amount": amount,
        "returnUrl": f"https://t.me/mpayeasybot?start={payment_id}",
        "payerName": f"User_{user_id}",
        "description": f"شارژ ولت - پرداخت {payment_id}",
        "clientRefId": payment_id
    }
    
    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(url, json=data, headers=headers)
        
        if response.status_code == 200:
            result = response.json()
            payment_code = result.get("code", "")
            if payment_code:
                # ساخت لینک مستقیم پرداخت
                return f"https://api.payping.ir/v2/pay/start/{payment_code}"
            else:
                logger.error("کد پرداخت از PayPing دریافت نشد")
                return None
        elif response.status_code == 403:
            logger.error(f"PayPing 403 Error: {response.text}")
            return None
        else:
            logger.error(f"PayPing API Error: {response.status_code} - {response.text}")
            return None
            
    except httpx.RequestError as e:
        logger.error(f"PayPing Connection Error: {e}")
        return None
    except Exception as e:
        logger.error(f"PayPing General Error: {e}")
        return None

def main():
    """تابع اصلی اجرای بات"""
    # ساخت اپلیکیشن بات
    application = Application.builder().token(BOT_TOKEN).build()
    
    # اضافه کردن هندلرها
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button_handler))
    
    # اضافه کردن مدیریت خطا
    application.add_error_handler(error_handler)
    
    # شروع بات
    logger.info("بات پرداخت آسان شروع به کار کرد...")
    application.run_polling()

if __name__ == "__main__":
    main()