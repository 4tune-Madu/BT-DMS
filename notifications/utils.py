from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer
"""
Helper notification function to send real-time notifications to users using Django Channels.
"""

def push_notification(
    user,
    title,
    message
):

    channel_layer = get_channel_layer()

    async_to_sync(
        channel_layer.group_send
    )(
        f"user_{user.id}",
        {
            "type": "send_notification",
            "title": title,
            "message": message,
        }
    )