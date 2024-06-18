import logging
from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer

logger = logging.getLogger(__name__)

# use channel layer to send message to frontend
channel_layer = get_channel_layer()


def handle_ws_sensors_events(message_type, message_data):
    if message_type == "<todo>":  # TODO: remove after the first element is added
        handle_todo_message(message_data)


# TODO: remove todo message below
def handle_todo_message(message_data):
    async_to_sync(channel_layer.group_send)(
        "frontier",  # group name
        {
            "type": "frontier",  # consumer func handler's name
            "data": {
                "event": "test",
                "age": 18
            },
        },
    )
    logger.debug(f'received data for todo message data: {message_data}')
