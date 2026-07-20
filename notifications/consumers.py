from channels.generic.websocket import AsyncWebsocketConsumer
import json


class NotificationConsumer(AsyncWebsocketConsumer):

    async def connect(self):

        try:
            user = self.scope["user"]
    
            print("WS USER:", user)
            print("AUTH:", user.is_authenticated)
    
            if user.is_anonymous:
                print("REJECTED: anonymous")
                await self.close()
                return
    
            self.group_name = f"user_{user.id}"
    
            await self.channel_layer.group_add(
                self.group_name,
                self.channel_name
            )
    
            await self.accept()
    
            print("WS CONNECTED SUCCESSFULLY")
    
        except Exception as e:
            print("WS ERROR IN CONNECT:", str(e))
            await self.close()
            

    async def disconnect(self, close_code):

        print(f"[WS DISCONNECT] Code: {close_code}")

        await self.channel_layer.group_discard(
            self.group_name,
            self.channel_name
        )

    async def send_notification(self, event):

        print(f"[WS MESSAGE] Event received: {event}")

        await self.send(
            text_data=json.dumps({
                "title": event["title"],
                "message": event["message"]
            })
        )