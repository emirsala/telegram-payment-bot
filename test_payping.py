import requests
import json
from config import PAYPING_MERCHANT

def test_payping_connection():
    """تست اتصال به PayPing API"""
    url = "https://api.payping.ir/v2/ping"
    headers = {
        "Authorization": f"Bearer {PAYPING_MERCHANT}",
        "Content-Type": "application/json"
    }
    
    try:
        response = requests.get(url, headers=headers)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            print("✅ اتصال به PayPing موفقیت‌آمیز بود!")
            return True
        else:
            print("❌ خطا در اتصال به PayPing")
            return False
            
    except Exception as e:
        print(f"❌ خطا در اتصال: {e}")
        return False

def test_create_payment():
    """تست ایجاد پرداخت در PayPing"""
    url = "https://api.payping.ir/v2/pay"
    headers = {
        "Authorization": f"Bearer {PAYPING_MERCHANT}",
        "Content-Type": "application/json"
    }
    
    data = {
        "amount": 100000,  # 100 هزار تومان
        "returnUrl": "https://t.me/mpayeasybot",
        "payerName": "Test User",
        "description": "تست پرداخت",
        "clientRefId": "test_123"
    }
    
    try:
        response = requests.post(url, json=data, headers=headers)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ پرداخت ایجاد شد. کد پرداخت: {result.get('code', 'N/A')}")
            return result.get('code')
        else:
            print("❌ خطا در ایجاد پرداخت")
            return None
            
    except Exception as e:
        print(f"❌ خطا در ایجاد پرداخت: {e}")
        return None

if __name__ == "__main__":
    print("🧪 تست PayPing API")
    print("=" * 30)
    
    print("\n1. تست اتصال...")
    test_payping_connection()
    
    print("\n2. تست ایجاد پرداخت...")
    test_create_payment()