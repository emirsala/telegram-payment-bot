#!/bin/bash
# Hızlı Railway Deploy Script

echo "🚀 Telegram Payment Bot - Railway Deploy Script"
echo "=============================================="

# Renkler
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Fonksiyonlar
print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_info() {
    echo -e "${YELLOW}ℹ️  $1${NC}"
}

# Git kontrolü
if [ ! -d ".git" ]; then
    print_info "Git repository'si bulunamadı, oluşturuluyor..."
    git init
    git add .
    git commit -m "Initial commit - Telegram Payment Bot"
    print_success "Git repository'si oluşturuldu"
fi

# GitHub remote kontrolü
if ! git remote get-url origin &> /dev/null; then
    print_info "GitHub remote'u bulunamadı."
    echo -n "GitHub repository URL'nizi girin (örn: https://github.com/kullaniciadi/repo.git): "
    read github_url
    git remote add origin $github_url
    git branch -M main
    git push -u origin main
    print_success "GitHub'a push yapıldı"
else
    print_info "Mevcut GitHub repository'sine push yapılıyor..."
    git add .
    git commit -m "Railway deploy için güncelleme"
    git push origin main
    print_success "GitHub'a push yapıldı"
fi

# Railway CLI kontrolü
if ! command -v railway &> /dev/null; then
    print_info "Railway CLI kuruluyor..."
    npm install -g @railway/cli
    print_success "Railway CLI kuruldu"
fi

# Railway login
print_info "Railway'e giriş yapılıyor..."
railway login

# Railway projesi oluşturma
print_info "Railway projesi oluşturuluyor..."
railway init

# Environment variables ayarlama
print_info "Environment variables ayarlanıyor..."
railway variables set BOT_TOKEN=8634422951:AAFhlSJaDBJjCh3OHilmSQAkcQL_IUozprY
railway variables set PAYPING_MERCHANT=1A4B1D159BA2A8CF945AFFB5B9CBDD2FF21F61C7379B8DA34A8321337E68A0AF-1
print_success "Environment variables ayarlandı"

# Deploy
print_info "Railway'e deploy ediliyor..."
railway up

print_success "🎉 Deploy tamamlandı!"
print_info "Botunuz artık Railway'de 7/24 çalışıyor."
print_info "Dashboard: https://railway.app"
echo ""
echo "Botunuzu test etmek için:"
echo "1. Telegram'da @mpayeasybot bulun"
echo "2. /start komutunu gönderin"
echo "3. Ödeme akışını test edin"