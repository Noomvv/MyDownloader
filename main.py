import os
import asyncio
from telethon import TelegramClient, events

# --- НАСТРОЙКИ ---
api_id = 30918501  # Вставьте ваш API ID (число)
api_hash = "89adaf053c828aea390876be26e457a4"  # Вставьте ваш API Hash (строка)
channel_link = "https://t.me/fabrika_karkasov"  # Ссылка на канал или @username

# Названия папок
BASE_DIR = "telegram_media"
PHOTO_DIR = os.path.join(BASE_DIR, "photos")
VIDEO_DIR = os.path.join(BASE_DIR, "videos")


async def main():
    # Авторизация
    client = TelegramClient("my_session", api_id, api_hash)
    await client.start()
    print("Проверка авторизации успешна!")

    # Создаем папки
    os.makedirs(PHOTO_DIR, exist_ok=True)
    os.makedirs(VIDEO_DIR, exist_ok=True)

    print(f"Начинаю скачивание из: {channel_link}")

    # Перебор сообщений
    # limit=None означает "скачать всё". Для теста можете поставить limit=10
    async for message in client.iter_messages(channel_link, limit=None):
        try:
            path = None

            # Если это фото
            if message.photo:
                path = await message.download_media(file=PHOTO_DIR)
                print(f"Скачано фото: {path}")

            # Если это видео (включая круглые видео и гифки)
            elif message.video or (
                message.document and message.document.mime_type.startswith("video/")
            ):
                path = await message.download_media(file=VIDEO_DIR)
                print(f"Скачано видео: {path}")

            # Небольшая пауза, чтобы Telegram не заблокировал за подозрительную активность
            if path:
                await asyncio.sleep(1)

        except Exception as e:
            print(f"Ошибка при скачивании сообщения {message.id}: {e}")

    print("-" * 30)
    print("Загрузка завершена!")
    await client.disconnect()


if __name__ == "__main__":
    asyncio.run(main())
