# Telegram Payment Bot - Quick Railway Deploy

Bu repository Telegram için ödeme botu içerir. Railway'e deploy ederek 7/24 çalışmasını sağlayabilirsiniz.

## 🚀 Hızlı Deploy

### 1. GitHub'da Repository Oluştur
1. GitHub'da yeni bir repository oluşturun
2. Tüm dosyaları pushlayın:

```bash
git init
git add .
git commit -m "Telegram Payment Bot"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git push -u origin main
```

### 2. Railway'e Deploy Et

#### Web Arayüzü (Önerilen):
1. [Railway.app](https://railway.app) adresine gidin
2. GitHub hesabınızla giriş yapın
3. "New Project" → "Deploy from GitHub"
4. Repository'nizi seçin
5. Environment Variables ayarlayın:
   - `BOT_TOKEN`: `8634422951:AAFhlSJaDBJjCh3OHilmSQAkcQL_IUozprY`
   - `PAYPING_MERCHANT`: `1A4B1D159BA2A8CF945AFFB5B9CBDD2FF21F61C7379B8DA34A8321337E68A0AF-1`
6. "Deploy" butonuna tıklayın

#### CLI ile:
```bash
npm install -g @railway/cli
railway login
railway init
railway variables set BOT_TOKEN=8634422951:AAFhlSJaDBJjCh3OHilmSQAkcQL_IUozprY
railway variables set PAYPING_MERCHANT=1A4B1D159BA2A8CF945AFFB5B9CBDD2FF21F61C7379B8DA34A8321337E68A0AF-1
railway up
```

### 3. Botun Çalıştığını Kontrol Et
1. Railway dashboard'dan "Logs" sekmesine gidin
2. Botun başarıyla başladığını doğrulayın
3. Telegram'da botu bulun: @mpayeasybot
4. `/start` komutunu gönderin

## 📋 Özellikler
- 7/24 çalışma
- PayPing ile ödeme entegrasyonu
- Farsça dil desteği
- Güvenli ödeme işlemleri

## ⚠️ Önemli Notlar
- Railway ücretsiz hesapla 500 saat aylık çalışma süresi sunar
- PayPing API bağlantısı için IP kısıtlamalarını kontrol edin
- VPN kullanımı ödeme işlemlerinde sorun yaratabilir

## 🔧 Destek
Herhangi bir sorun yaşarsanız Railway logs'tan hata mesajlarını kontrol edebilirsiniz.