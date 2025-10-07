# Baixar Vídeos do Telegram

Script para baixar vídeos de canais do Telegram automaticamente.

## Instalação

```bash
pip install telethon tqdm python-dotenv
```

## Configuração

1. Copie o arquivo `env.example` para `.env`:
```bash
cp env.example .env
```

2. Edite o arquivo `.env` com suas credenciais do Telegram:
```
API_ID=seu_api_id
API_HASH=seu_api_hash
SESSION_NAME=meu_session
```

3. Obtenha suas credenciais em: https://my.telegram.org

## Uso

### Listar canais disponíveis
```bash
python3 listar_canais.py
```

### Baixar vídeos de um canal
1. Edite o arquivo `teste.py` e configure:
   - `channel_input`: ID do canal
   - `out_folder`: Pasta de destino
   - `max_videos`: Limite de vídeos (None para baixar todos)

2. Execute:
```bash
python3 teste.py
```

## Recursos

- ✅ Download com progresso em tempo real
- ✅ Mostra porcentagem e bytes baixados
- ✅ Baixa do mais antigo para o mais recente
- ✅ Tratamento de erros
- ✅ Limite configurável de vídeos

## Segurança

- Credenciais armazenadas em `.env`
- Arquivo `.env` está no `.gitignore`
- Nunca commite suas credenciais

