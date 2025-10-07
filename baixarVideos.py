from telethon import TelegramClient
import os
import asyncio
from tqdm import tqdm
import time
from dotenv import load_dotenv

load_dotenv()

api_id = int(os.getenv('API_ID'))
api_hash = os.getenv('API_HASH')
session_name = os.getenv('SESSION_NAME')
channel_input = -1002248935635
out_folder = 'NodeJS'
max_videos = 1000

os.makedirs(out_folder, exist_ok=True)

client = TelegramClient(session_name, api_id, api_hash, use_ipv6=False)

def progress_callback(current, total, filename):
    percent = (current / total) * 100
    print(f"\r📥 {filename[:40]}... {percent:.1f}% ({current}/{total} bytes)", end="", flush=True)

async def main():
    try:
        print(f"Resolvendo canal: {channel_input}")
        channel_entity = await client.get_entity(channel_input)
        print(f"Iniciando download de vídeos do canal: {channel_entity.title}")

        print("🚀 Iniciando download...")
        downloaded_count = 0
        
        async for msg in client.iter_messages(channel_entity, limit=None, reverse=True):
            if msg.video or (msg.document and (msg.document.mime_type or '').startswith('video')):
                if max_videos and downloaded_count >= max_videos:
                    print(f"\n⏹️ Limite de {max_videos} vídeos atingido!")
                    break
                    
                try:
                    if msg.file and msg.file.name:
                        filename = msg.file.name
                    else:
                        filename = f"{msg.id}_{msg.date.strftime('%Y%m%d_%H%M%S')}.mp4"

                    downloaded_count += 1
                    print(f"\n📺 Vídeo {downloaded_count}: {filename}")
                    print("=" * 60)
                    
                    def progress_callback_wrapper(current, total):
                        progress_callback(current, total, filename)
                    
                    path = await msg.download_media(
                        file=os.path.join(out_folder, filename),
                        progress_callback=progress_callback_wrapper
                    )
                    
                    print(f"\n✅ Concluído: {os.path.basename(path)}")
                    print(f"📁 Salvo em: {path}")
                    print("=" * 60)
                    
                except Exception as e:
                    print(f"\n❌ Erro ao baixar {filename}: {e}")
                    print("=" * 60)
                    continue

        print(f"\n🎉 Concluído! Todos os vídeos foram baixados em '{out_folder}'")
    except Exception as e:
        print(f"❌ Erro durante a execução: {e}")

if __name__ == '__main__':
    with client:
        client.loop.run_until_complete(main())