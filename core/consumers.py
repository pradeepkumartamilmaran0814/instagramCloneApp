import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from django.contrib.auth.models import User
from .models import Message

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.username = self.scope['url_route']['kwargs']['username']
        self.room_name = self.get_room_name(
            self.scope['user'].username,
            self.username
        )
        self.room_group_name = f'chat_{self.room_name}'

        # Join room group
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )

        await self.accept()

    async def disconnect(self, close_code):
        # Leave room group
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    async def receive(self, text_data):
        data = json.loads(text_data)
        message = data['message']
        username = data['username']
        receiver = data['receiver']

        # Save message to database
        await self.save_message(username, receiver, message)

        # Send message to room group
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'chat_message',
                'message': message,
                'username': username,
                'receiver': receiver
            }
        )

    async def chat_message(self, event):
        message = event['message']
        username = event['username']
        receiver = event['receiver']

        # Send message to WebSocket
        await self.send(text_data=json.dumps({
            'message': message,
            'username': username,
            'receiver': receiver
        }))

    @database_sync_to_async
    def save_message(self, username, receiver, message):
        sender = User.objects.get(username=username)
        receiver_user = User.objects.get(username=receiver)
        Message.objects.create(
            sender=sender,
            receiver=receiver_user,
            message=message
        )

    def get_room_name(self, user1, user2):
        # Create consistent room name regardless of order
        return '_'.join(sorted([user1, user2]))
