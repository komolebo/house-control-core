import json
from channels.generic.websocket import WebsocketConsumer
from .handlers import handle_ws_sensors_events

class SensorsConsumer(WebsocketConsumer):

    def connect(self):
        self.accept()

    def disconnect(self, code):
        pass

    def receive(self, text_data=None, bytes_data=None):
        text_data_json = json.loads(text_data)
        message_type = text_data_json.get('type')
        message_data = text_data_json.get('data')
        print(f"received message {message_type} -> {message_data}")
        handle_ws_sensors_events(message_type, message_data)
