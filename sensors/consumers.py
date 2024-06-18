import json

from asgiref.sync import async_to_sync
from channels.generic.websocket import WebsocketConsumer
from .handlers import handle_ws_sensors_events

GROUP_NAME = 'frontier'


class SensorsConsumer(WebsocketConsumer):

    def connect(self):
        async_to_sync(self.channel_layer.group_add)(
            GROUP_NAME,
            self.channel_name
        )
        self.accept()

    def disconnect(self, code):
        async_to_sync(self.channel_layer.group_discard)(
            GROUP_NAME,
            self.channel_name
        )
        self.close()

    def receive(self, text_data=None, bytes_data=None):
        text_data_json = json.loads(text_data)

        message_type = text_data_json.get('event')
        message_data = text_data_json.get('data')

        handle_ws_sensors_events(message_type, message_data)

    def frontier(self, message):
        async_to_sync(self.send(text_data=json.dumps(
            message.get('data')
        )))
