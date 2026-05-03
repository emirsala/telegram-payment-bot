#!/usr/bin/env python3
"""
اسکریپت تست برای بررسی تنظیمات بات پرداخت آسان
"""

import os
import sys
import json
import requests

def test_config():
    """تنظیمات پیکربندی"""
    print("🔍 در حال بررسی تنظیمات...")
    
    try:
        from config import BOT_TOKEN, PAYPING_MERCHANT, AMOUNTS, GATEWAYS
        
        if not BOT_TOKEN:
            print("❌ BOT_TOKEN تنظیم نشده است")
            return False
            
        if not PAYPING_MERCHANT:
            print("❌ PAYPING_MERCHANT تنظیم نشده است")
            return False
            
        print(f"✅ BOT_TOKEN: {BOT_TOKEN[:10]}...")
        print(f"✅ PAYPING_MERCHANT: {PAYPING_MERCHANT[:10]}...")
        print(f"✅ تعداد مبالغ: {len(AMOUNTS)}")
        print(f"✅ تعداد درگاه‌ها: {len(GATEWAYS)}")
        
        return True
        
    except ImportError as e:
        print(f"❌ خطا در ایمپورت تنظیمات: {e}")
        return False

def test_telegram_api():
    """تست API تلگرام"""
    print("\n📱 در حال تست API تلگرام...")
    
    try:
        from config import BOT_TOKEN
        
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/getMe"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("ok"):
                bot_info = data.get("result", {})
                print(f"✅ بات فعال است: @{bot_info.get('username')}")
                return True
            else:
                print(f"❌ خطای تلگرام: {data.get('description')}")
                return False
        else:
            print(f"❌ خطای اتصال به تلگرام: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ خطا در تست تلگرام: {e}")
        return False

def test_payping_connection():
    """تست اتصال به PayPing"""
    print("\n💳 در حال تست اتصال PayPing...")
    
    try:
        from config import PAYPING_MERCHANT
        
        url = "https://api.payping.ir/v2/auth/test"
        headers = {
            "Authorization": f"Bearer {PAYPING_MERCHANT}",
            "Content-Type": "application/json"
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            print("✅ اتصال به PayPing موفق بود")
            return True
        elif response.status_code == 403:
            print("⚠️ توکن PayPing معتبر نیست یا دسترسی ندارید")
            return False
        else:
            print(f"⚠️ خطای PayPing: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"⚠️ خطا در تست PayPing: {e}")
        return False

def main():
    """تابع اصلی تست"""
    print("🚀 شروع تست بات پرداخت آسان")
    print("=" * 40)
    
    results = []
    
    # تست تنظیمات
    results.append(test_config())
    
    # تست تلگرام
    results.append(test_telegram_api())
    
    # تست PayPing
    results.append(test_payping_connection())
    
    print("\n" + "=" * 40)
    print("📊 نتایج تست:")
    
    if all(results):
        print("✅ همه تست‌ها با موفقیت انجام شد!")
        print("🎉 بات آماده اجراست")
        return 0
    else:
        print("⚠️ برخی تست‌ها ناموفق بودند")
        print("🔧 لطفاً تنظیمات را بررسی کنید")
        return 1

if __name__ == "__main__":
    sys.exit(main())