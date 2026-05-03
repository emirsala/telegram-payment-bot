# راهنمای استقرار بات تلگرام پرداخت آسان

## 🚀 آماده‌سازی برای استقرار در Railway/Render

### 📋 پیش‌نیازها
- حساب کاربری در Railway یا Render
- توکن بات تلگرام (@BotFather)
- کد مرچنت PayPing

### 🔧 مراحل استقرار

#### 1. Railway (توصیه‌شده)

1. **ایجاد پروژه جدید:**
   ```bash
   # نصب CLI Railway
   npm install -g @railway/cli
   
   # لاگین به Railway
   railway login
   
   # ایجاد پروژه
   railway init
   ```

2. **استقرار خودکار از GitHub:**
   - به dashboard.railway.app بروید
   - "New Project" → "Deploy from GitHub"
   - ریپوزیتوری خود را انتخاب کنید
   - Railway به‌طور خودکار Procfile را شناسایی می‌کند

3. **تنظیم متغیرهای محیطی:**
   ```bash
   railway variables set BOT_TOKEN=8634422951:AAFhlSJaDBJjCh3OHilmSQAkcQL_IUozprY
   railway variables set PAYPING_MERCHANT=1A4B1D159BA2A8CF945AFFB5B9CBDD2FF21F61C7379B8DA34A8321337E68A0AF-1
   ```

4. **استقرار نهایی:**
   ```bash
   railway up
   ```

#### 2. Render

1. **ایجاد Web Service جدید:**
   - به render.com بروید
   - "New" → "Web Service"
   - ریپوزیتوری GitHub خود را متصل کنید

2. **تنظیمات استقرار:**
   ```
   Name: payeasy-bot
   Environment: Python
   Build Command: pip install -r requirements.txt
   Start Command: python payment_bot.py
   ```

3. **تنظیم Environment Variables:**
   ```
   BOT_TOKEN=8634422951:AAFhlSJaDBJjCh3OHilmSQAkcQL_IUozprY
   PAYPING_MERCHANT=1A4B1D159BA2A8CF945AFFB5B9CBDD2FF21F61C7379B8DA34A8321337E68A0AF-1
   ```

### 📁 ساختار فایل‌های مورد نیاز

```
payeasy-bot/
├── payment_bot.py      # فایل اصلی بات
├── config.py           # تنظیمات بات
├── logger.py           # لاگینگ پیشرفته
├── requirements.txt    # وابستگی‌ها
├── Procfile           # تنظیمات استقرار
├── payments.json      # دیتابیس پرداخت‌ها (به‌طور خودکار ساخته می‌شود)
└── bot.log           # فایل لاگ (به‌طور خودکار ساخته می‌شود)
```

### 🔍 بررسی عملکرد بات

پس از استقرار موفق:

1. **بررسی لاگ‌ها:**
   ```bash
   # Railway
   railway logs
   
   # Render
   # از طریق داشبورد Web Service
   ```

2. **تست بات:**
   - به بات @mpayeasybot بروید
   - روی "شروع" یا /start کلیک کنید
   - یک مبلغ را انتخاب کنید
   - درگاه PayPing را انتخاب کنید
   - روی دکمه پرداخت کلیک کنید

### ⚠️ نکات مهم

1. **VPN و پروکسی:**
   - به کاربران اطلاع دهید که VPN را خاموش کنند
   - پروکسی تلگرام مشکلی ندارد

2. **PayPing:**
   - اطمینان حاصل کنید که کد مرچنت معتبر است
   - در صورت خطای 403، با پشتیبانی PayPing تماس بگیرید

3. **منابع سرور:**
   - بات بسیار سبک است و منابع کمی مصرف می‌کند
   - برای تست می‌توانید از پلن رایگان Railway استفاده کنید

### 🔄 به‌روزرسانی بات

برای به‌روزرسانی بات:

1. **تغییرات را پوش کنید:**
   ```bash
   git add .
   git commit -m "Update bot"
   git push origin main
   ```

2. **Railway به‌طور خودکار دوباره استقرار می‌دهد**
3. **در Render باید دستی "Manual Deploy" بزنید**

### 🆘 عیب‌یابی

#### بات استارت نمی‌شود
- لاگ‌ها را بررسی کنید
- توکن بات را چک کنید
- متغیرهای محیطی را بررسی کنید

#### PayPing کار نمی‌کند
- کد مرچنت را بررسی کنید
- اتصال اینترنت سرور را چک کنید
- با پشتیبانی PayPing تماس بگیرید

#### کاربران نمی‌توانند پرداخت کنند
- به آن‌ها یادآوری کنید VPN را خاموش کنند
- بررسی کنید که آیا PayPing در دسترس است یا نه

### 📞 پشتیبانی

در صورت بروز مشکل:
1. ابتدا لاگ‌ها را بررسی کنید
2. تنظیمات را دوباره چک کنید
3. اگر مشکل حل نشد، با پشتیبانی ارائه‌دهنده خدمات (Railway/Render) تماس بگیرید

---

**🎉 موفق باشید! بات شما آماده استفاده است.**