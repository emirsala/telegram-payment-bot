#!/bin/bash

echo "🚀 راه‌اندازی بات پرداخت آسان..."
echo "📋 بررسی پیش‌نیازها..."

# بررسی پایتون
if ! command -v python3 &> /dev/null; then
    echo "❌ پایتون 3 نصب نیست!"
    exit 1
fi

# بررسی فایل تنظیمات
if [ ! -f "config.py" ]; then
    echo "❌ فایل config.py یافت نشد!"
    exit 1
fi

# بررسی فایل اصلی
if [ ! -f "payment_bot.py" ]; then
    echo "❌ فایل payment_bot.py یافت نشد!"
    exit 1
fi

echo "✅ همه چیز آماده است!"
echo "🤖 در حال اجرای بات..."
echo ""

python3 payment_bot.py