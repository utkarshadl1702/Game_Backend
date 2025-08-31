import asyncio
import websockets

async def test():
    uri = "ws://127.0.0.1:8000/ws"
    async with websockets.connect(uri) as websocket:
        await websocket.send("hello from python client")
        response = await websocket.recv()
        print("Received:", response)

asyncio.run(test())
