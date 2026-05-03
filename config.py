# تنظیمات بات پرداخت
BOT_TOKEN = "8634422951:AAFhlSJaDBJjCh3OHilmSQAkcQL_IUozprY"
PAYPING_MERCHANT = "1A4B1D159BA2A8CF945AFFB5B9CBDD2FF21F61C7379B8DA34A8321337E68A0AF-1"

# آدرس بازگشت پس از پرداخت
RETURN_URL = "https://t.me/mpayeasybot"

# تنظیمات PayPing
PAYPING_API_URL = "https://api.payping.ir/v2/pay"

# مبالغ قابل انتخاب (به تومان)
AMOUNTS = {
    "100k": 100000,
    "200k": 200000,
    "500k": 500000,
    "1m": 1000000,
    "2m": 2000000
}

# درگاه‌های پرداخت
GATEWAYS = {
    "payping": "PayPing",
    "zarinpal": "ZarinPal", 
    "shaparak": "Shaparak"
}