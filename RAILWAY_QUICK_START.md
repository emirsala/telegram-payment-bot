# One-Click Railway Deploy

[![Deploy on Railway](https://railway.app/button.svg)](https://railway.app/new/template?template=https%3A%2F%2Fgithub.com%2Fyour-username%2Ftelegram-payment-bot&envs=BOT_TOKEN%2CPAYPING_MERCHANT&BOT_TOKENDesc=Telegram%20Bot%20Token%20from%20%40BotFather&PAYPING_MERCHANTDesc=PayPing%20Merchant%20Code)

## Hızlı Kurulum

1. **GitHub'da Repository Oluştur:**
   - Bu dosyaları kendi GitHub hesabınızda yeni bir repository'e yükleyin
   - Repository adı örneğin: `telegram-payment-bot`

2. **Railway'e Bağlan:**
   - [Railway.app](https://railway.app) adresine gidin
   - GitHub hesabınızla giriş yapın
   - "New Project" → "Deploy from GitHub"
   - Repository'nizi seçin

3. **Environment Variables Ayarlayın:**
   ```
   BOT_TOKEN=8634422951:AAFhlSJaDBJjCh3OHilmSQAkcQL_IUozprY
   PAYPING_MERCHANT=1A4B1D159BA2A8CF945AFFB5B9CBDD2FF21F61C7379B8DA34A8321337E68A0AF-1
   ```

4. **Deploy Et:**
   - Deploy butonuna tıklayın
   - 2-3 dakika içinde botunuz çalışmaya başlar

## Özellikler
- ✅ 7/24 çalışma
- ✅ Ücretsiz hosting (500 saat/ay)
- ✅ Otomatik restart
- ✅ SSL sertifikası
- ✅ Log takibi

## Botun Çalıştığını Kontrol Etme
1. Railway dashboard'dan "Logs" sekmesine gidin
2. Botun başarıyla başladığını doğrulayın
3. Telegram'da botu bulun: @mpayeasybot
4. `/start` komutunu gönderin

## Sorun Giderme
- **Bot cevap vermiyorsa:** Railway logs'tan hata mesajlarını kontrol edin
- **PayPing bağlantı hatası:** IP kısıtlamalarını kontrol edin, VPN'yi kapatın
- **Token hatası:** Bot token'ının doğru olduğundan emin olun

## Destek
Herhangi bir sorun yaşarsanız Railway dashboard'dan logları kontrol edebilirsiniz.