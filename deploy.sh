#!/bin/bash
# Railway deployment script for Telegram Payment Bot

echo "🚀 Deploying Telegram Payment Bot to Railway..."

# Install dependencies
echo "📦 Installing dependencies..."
pip install -r requirements.txt

# Create necessary directories
echo "📁 Creating directories..."
mkdir -p logs

# Start the bot
echo "🤖 Starting Telegram Payment Bot..."
python3 payment_bot.py