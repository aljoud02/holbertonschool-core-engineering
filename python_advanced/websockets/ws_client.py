#!/usr/bin/env python3
"""Minimal asynchronous WebSocket client."""

import asyncio
import websockets


async def connect_and_send(uri: str, text: str) -> str:
    """Connect to a WebSocket URI, send text once, and return response."""
    async with websockets.connect(uri) as websocket:
        await websocket.send(text)
        response = await websocket.recv()
        return str(response)


async def main():
    """Send 'Hello WebSocket' to the local server and print response."""
    response = await connect_and_send("ws://localhost:8765", "Hello WebSocket")
    print(response, end="")


if __name__ == "__main__":
    asyncio.run(main())
