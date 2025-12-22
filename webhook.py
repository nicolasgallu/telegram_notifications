from flask import Flask, request
from telegram_logic import enviar_mensaje_telegram
from dotenv import load_dotenv
import asyncio
import os

load_dotenv()

# Configuración
telegram_token = os.getenv("TELEGRAM_BOT_TOKEN")

app = Flask(__name__)


@app.route('/webhook', methods=['POST'])
def webhook():
    if request.method == 'POST':
        payload = request.get_json()
        mensaje= payload['mensaje']
        telegram_chat_ids= payload['telegram_chat_ids']
        asyncio.run(enviar_mensaje_telegram (mensaje, telegram_chat_ids, telegram_token))
        return 'Webhook received successfully', 200


if __name__ == '__main__':
    app.run(debug=True)
