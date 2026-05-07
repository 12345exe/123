import asyncio
import websockets
import json

users = {}

async def handler(websocket):
    username = None
    try:
        async for message in websocket:
            data = json.loads(message)
            if data.get("type") == "login":
                username = data.get("username")
                users[username] = websocket
                print(f"Пользователь {username} в сети!")
            elif data.get("type") == "message":
                target = data.get("to")
                if target in users:
                    await users[target].send(json.dumps({
                        "from": username,
                        "content": data.get("content")
                    }))
    except:
        pass
    finally:
        if username in users:
            del users[username]

async def main():
    import os
    port = int(os.environ.get("PORT", 10000))
    async with websockets.serve(handler, "0.0.0.0", port):
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())
