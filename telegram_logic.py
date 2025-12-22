from telegram import Bot
from telegram.error import TelegramError, BadRequest, Forbidden


async def enviar_mensaje_telegram(mensaje, telegram_contacts, telegram_token):
    """
    Envía el mensaje de texto a todos los chat_ids configurados.
    """
    bot = Bot(token=telegram_token)

    for chat_id in telegram_contacts:
        chat_id = chat_id.strip()
        try:
            await bot.send_message(chat_id=chat_id, text=mensaje, parse_mode="HTML")
            print(f"Mensaje enviado correctamente a {chat_id}")
        except (BadRequest, Forbidden) as e:
            print(f"No se pudo enviar mensaje a {chat_id}: {e}")
            continue
        except TelegramError as e:
            print(f"Error general al enviar mensaje a {chat_id}: {e}")
            continue
        except Exception as e:
            print(f"Error inesperado con {chat_id}: {e}")
            continue
