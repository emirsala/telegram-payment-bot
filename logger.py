import logging

# تنظیمات لاگینگ پیشرفته
def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('bot.log', encoding='utf-8'),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(__name__)

def log_payment_attempt(user_id, username, amount, gateway, status, payment_id=None, error=None):
    """لاگ کردن تلاش‌های پرداخت"""
    logger = logging.getLogger('payment_logger')
    
    log_data = {
        'user_id': user_id,
        'username': username,
        'amount': amount,
        'gateway': gateway,
        'status': status,
        'payment_id': payment_id,
        'error': str(error) if error else None
    }
    
    if status == 'success':
        logger.info(f"پرداخت موفق - کاربر: {username} - مبلغ: {amount} - درگاه: {gateway}")
    elif status == 'failed':
        logger.error(f"پرداخت ناموفق - کاربر: {username} - مبلغ: {amount} - درگاه: {gateway} - خطا: {error}")
    else:
        logger.info(f"تلاش برای پرداخت - کاربر: {username} - مبلغ: {amount} - درگاه: {gateway}")
    
    return log_data