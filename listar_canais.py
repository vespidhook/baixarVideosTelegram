from telethon import TelegramClient
import os
import asyncio
from dotenv import load_dotenv

load_dotenv()

api_id = int(os.getenv('API_ID'))
api_hash = os.getenv('API_HASH')
session_name = os.getenv('SESSION_NAME')

client = TelegramClient(session_name, api_id, api_hash, use_ipv6=False)

async def main():
    try:
        print("Listando canais e grupos que você tem acesso...")
        print("=" * 50)
        
        async for dialog in client.iter_dialogs():
            if dialog.is_channel or dialog.is_group:
                print(f"📺 {dialog.name}")
                print(f"   ID: {dialog.id}")
                print(f"   Username: @{dialog.entity.username}" if dialog.entity.username else "   Username: Nenhum")
                print(f"   Tipo: {'Canal' if dialog.is_channel else 'Grupo'}")
                print("-" * 30)
        
        print("\n✅ Lista concluída!")
        print("\n💡 Dica: Procure por canais que contenham 'c-sharp' ou 'C#' no nome")
        
    except Exception as e:
        print(f"❌ Erro: {e}")

if __name__ == '__main__':
    with client:
        client.loop.run_until_complete(main())
