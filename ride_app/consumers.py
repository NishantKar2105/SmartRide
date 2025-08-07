from channels.generic.websocket import AsyncWebsocketConsumer
import json

class RideConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        await self.accept()
        await self.send(text_data=json.dumps({
            'message': 'Connected to SmartRide WebSocket'
        }))

    async def disconnect(self, close_code):
        pass

    async def receive(self, text_data):
        data = json.loads(text_data)
        await self.send(text_data=json.dumps({
            'response': f"Received: {data.get('message')}"
        }))
