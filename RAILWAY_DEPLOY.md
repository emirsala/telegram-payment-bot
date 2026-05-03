# Railway Deployment Guide - Quick Setup

## 1. Railway'e Bağlanma

### Web Üzerinden:
1. [Railway.app](https://railway.app) adresine gidin
2. GitHub hesabınızla giriş yapın
3. "New Project" → "Deploy from GitHub" seçin
4. Bu repository'yi seçin

### CLI Üzerinden:
```bash
# Railway CLI ile giriş yap
railway login

# Proje oluştur
railway init

# Environment variables ayarla
railway variables set BOT_TOKEN=8634422951:AAFhlSJaDBJjCh3OHilmSQAkcQL_IUozprY
railway variables set PAYPING_MERCHANT=1A4B1D159BA2A8CF945AFFB5B9CBDD2FF21F61C7379B8DA34A8321337E68A0AF-1

# Deploy et
railway up
```

## 2. Manuel Deploy Adımları

1. **GitHub'da Yeni Repository Oluştur:**
   - Bu dosyaları yeni bir GitHub repository'sine pushlayın

2. **Railway'de Proje Oluştur:**
   - Railway dashboard'a gidin
   - "New Project" → "Deploy from GitHub"
   - Repository'nizi seçin

3. **Environment Variables Ayarlayın:**
   ```
   BOT_TOKEN=8634422951:AAFhlSJaDBJjCh3OHilmSQAkcQL_IUozprY
   PAYPING_MERCHANT=1A4B1D159BA2A8CF945AFFB5B9CBDD2FF21F61C7379B8DA34A8321337E68A0AF-1
   ```

4. **Deploy Butonuna Basın**

## 3. Botun Çalıştığını Kontrol Etme

1. **Railway Logs:**
   - Dashboard'dan logs sekmesine gidin
   - Botun başarıyla başladığını doğrulayın

2. **Telegram Test:**
   - Botunuzu Telegram'da bulun: @mpayeasybot
   - /start komutunu gönderin
   - Menülerin açıldığını kontrol edin

## 4. Sorun Giderme

**Bot cevap vermiyorsa:**
- Logs'ta hata mesajlarını kontrol edin
- Environment variables'ların doğru ayarlandığından emin olun
- Bot token'ının doğru olduğunu kontrol edin

**PayPing bağlantı hatası alıyorsanız:**
- PayPing panelinizden IP kısıtlamalarını kontrol edin
- VPN'yi kapatın
- PayPing merchant kodunuzun doğru olduğunu kontrol edin

## 5. Ücretsiz Kullanım Sınırları

Railway ücretsiz hesapla:
- 500 saat aylık çalışma süresi
- 1GB RAM
- Paylaşımlı CPU
- Ücretsiz PostgreSQL veritabanı

Bu sınırlar küçük botlar için yeterlidir.