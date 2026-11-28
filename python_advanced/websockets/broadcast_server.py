#!/usr/bin/env python3
"""Asynchronous WebSocket server implementing broadcast messaging."""

import asyncio
import websockets
from websockets.exceptions import ConnectionClosed

connected_clients = set()


async def broadcast(message: str):
    """Send a prefixed message to all currently connected clients."""
    payload = f"B:{message}"
    for client in list(connected_clients):
        try:
            await client.send(payload)
        except ConnectionClosed:
            connected_clients.discard(client)


async def connection_handler(websocket):
    """Register client, broadcast incoming messages to all, and clean up."""
    connected_clients.add(websocket)
    try:
        async for message in websocket:
            await broadcast(message)
    except ConnectionClosed:
        pass
    finally:
        connected_clients.discard(websocket)


async def main():
    """Start the broadcast WebSocket server on 127.0.0.1:8765."""
    async with websockets.serve(connection_handler, "127.0.0.1", 8765):
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())
