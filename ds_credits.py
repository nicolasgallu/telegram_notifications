import os
import requests
from telegram import Bot
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env
load_dotenv()

# Configuración
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
PROJECT_ID = os.getenv("DEEPSEEK_PROJECT_ID")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_IDS = os.getenv("TELEGRAM_CHAT_IDS").split(",")

print(DEEPSEEK_API_KEY, PROJECT_ID, TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_IDS)

def obtener_creditos_restantes():
    """
    Consulta el balance actual del usuario en DeepSeek.
    """
    url = "https://api.deepseek.com/user/balance"
    headers = {
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
        "Content-Type": "application/json",
    }

    resp = requests.get(url, headers=headers)
    resp.raise_for_status()
    data = resp.json()
    balance_info = data.get("balance_infos", [])
    if balance_info:
        return balance_info[0].get("total_balance")
    else:
        return None

async def enviar_mensaje_telegram(mensaje: str):
    """
    Envía el mensaje de texto a todos los chat_ids configurados.
    """
    bot = Bot(token=TELEGRAM_BOT_TOKEN)
    for chat_id in TELEGRAM_CHAT_IDS:
        await bot.send_message(chat_id=chat_id.strip(), text=mensaje)

async def run_credist_notify():
    """
    Obtiene los créditos y envía el reporte por Telegram.
    """
    try:
        creditos = obtener_creditos_restantes()
        if creditos is not None:
            mensaje = f"💰 Proyecto *{PROJECT_ID}* — Créditos restantes en DeepSeek: *{creditos} USD*"
        else:
            mensaje = f"⚠️ No se pudo obtener el balance del proyecto {PROJECT_ID}."
    except Exception as e:
        mensaje = f"❌ Error al obtener créditos de DeepSeek: {e}"

    await enviar_mensaje_telegram(mensaje)