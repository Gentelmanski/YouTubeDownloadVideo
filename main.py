import yt_dlp
import os


def download_with_yt_dlp(url, output_path="."):
    try:
        # Настройки для загрузки
        ydl_opts = {
            'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
            'format': 'best[height<=720]',  # Максимум 720p
            'noplaylist': True,
        }

        print("🚀 Начинаем загрузку...")

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # Получаем информацию о видео
            info = ydl.extract_info(url, download=False)

            print(f"📹 Видео: {info['title']}")
            print(f"⏱️ Продолжительность: {info['duration'] // 60}:{info['duration'] % 60:02d}")
            print(f"👤 Автор: {info['uploader']}")
            print(f"📦 Формат: {info['format']}")

            # Начинаем загрузку
            print("⬇️ Скачиваем...")
            ydl.download([url])

        print("✅ Загрузка завершена!")

    except Exception as e:
        print(f"❌ Ошибка: {e}")


# Установка yt-dlp:
# pip install yt-dlp

if __name__ == "__main__":
    url = input("Введите URL YouTube видео: ")
    path = input("Введите путь для сохранения (Enter для текущей директории): ") or "."
    download_with_yt_dlp(url, path)