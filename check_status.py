import json
from datetime import datetime

def check_payments():
    """بررسی وضعیت پرداخت‌ها"""
    try:
        with open('payments.json', 'r') as f:
            payments = json.load(f)
        
        print("📊 وضعیت پرداخت‌ها:")
        print("=" * 50)
        
        if not payments:
            print("هیچ پرداختی یافت نشد.")
            return
        
        for payment_id, payment in payments.items():
            print(f"🆔 شناسه: {payment_id}")
            print(f"👤 کاربر: @{payment.get('username', 'Unknown')}")
            print(f"💰 مبلغ: {payment.get('amount', 0):,} تومان")
            print(f"💳 درگاه: {payment.get('gateway', 'Unknown')}")
            print(f"📊 وضعیت: {payment.get('status', 'Unknown')}")
            print(f"📅 زمان: {payment.get('created_at', 'Unknown')}")
            print("-" * 30)
            
    except FileNotFoundError:
        print("فایل payments.json یافت نشد.")
    except json.JSONDecodeError:
        print("خطا در خواندن فایل payments.json")

def check_logs():
    """بررسی لاگ‌ها"""
    try:
        with open('bot.log', 'r') as f:
            logs = f.readlines()
        
        print("\n📋 آخرین لاگ‌ها:")
        print("=" * 50)
        
        # نمایش آخرین 10 خط لاگ
        for log in logs[-10:]:
            print(log.strip())
            
    except FileNotFoundError:
        print("فایل bot.log یافت نشد.")

if __name__ == "__main__":
    check_payments()
    check_logs()