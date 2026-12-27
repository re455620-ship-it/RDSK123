"""Servidor do Grau da Quebrada:  pip install websockets  e  python servidor.py"""
import asyncio, json, os
from websockets.asyncio.server import serve

jogadores = {}

async def atender(ws):
    try:
        async for msg in ws:
            d = json.loads(msg)
            if isinstance(d, list) and len(d) == 5 and all(isinstance(n, (int, float)) for n in d):
                jogadores[ws] = d
            await ws.send(json.dumps([v for k, v in jogadores.items() if k is not ws]))
    finally:
        jogadores.pop(ws, None)

def http(conexao, pedido):
    # responde páginas normais (checagem do Render); WebSocket segue adiante
    if pedido.headers.get("Upgrade", "").lower() != "websocket":
        return conexao.respond(200, "Servidor Grau da Quebrada online\n")

async def main():
    porta = int(os.environ.get("PORT", 8765))
    async with serve(atender, "0.0.0.0", porta, max_size=1000, process_request=http):
        print("Servidor ligado na porta", porta, flush=True)
        await asyncio.get_running_loop().create_future()

asyncio.run(main())
