#!/bin/bash
# AEGIS-Vanguard Colab Startup
echo "[1/3] Mounting Google Drive..."
python3 -c "from google.colab import drive; drive.mount('/content/drive')"

echo "[2/3] Installing Dependencies & Tunnel..."
wget -q https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64
chmod +x cloudflared-linux-amd64

echo "[3/3] Starting Runtime & Tunneling..."
# Jalankan backend
python3 api/server.py --port 8000 &

# Jalankan tunnel
./cloudflared-linux-amd64 tunnel --url http://localhost:8000 > tunnel.log 2>&1 &


echo "Waiting for tunnel URL..."
sleep 10
grep -oE "https://[a-zA-Z0-9.-]+\.trycloudflare\.com" tunnel.log
