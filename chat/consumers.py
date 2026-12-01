import json
from channels.db import database_sync_to_async
from channels.generic.websocket import AsyncWebsocketConsumer
from .models import Message

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.user = self.scope['user']
        if not self.user.is_authenticated:
            await self.close()
            return
        self.room = self.scope['url_route']['kwargs']['room']
        self.group = f'chat_{self.room}'
        await self.channel_layer.group_add(self.group,self.channel_name)
        await self.accept()
        
    async def disconnect(self, code):
        if hasattr(self, 'group'):
            await self.channel_layer.group_discard(self.group,self.channel_name)
        
    async def receive(self, text_data):
        data = json.loads(text_data)
        if data.get('type') == 'message':
            text = data.get('message', '').strip()[:500]
            if not text:
                return
            msg = await self.save_message(text)
            await self.channel_layer.group_send(self.group, {
                'type': 'chat.message',
                'username' : self.user.username,
                'message': text,
                'time' : msg.created.isoformat(timespec='seconds'),
            })
        elif data.get('type') == 'typing':
            await self.channel_layer.group_send(self.group, {
                'type': 'chat.typing',
                'username' : self.user.username,
            })
            
    async def chat_message(self, event):
        await self.send(text_data=json.dumps({
            'type' : 'message',
            'username' : event['username'],
            'message': event['message'],
            'time': event['time']
        }))
        

    async def chat_typing(self, event):
        if event['username'] != self.user.username:
            await self.send(text_data=json.dumps({
                'type' : 'typing',
                'username' : event['username'],
            }))
            
    @database_sync_to_async
    def save_message(self,text):
        return Message.objects.create(room=self.room,user=self.user,content=text)