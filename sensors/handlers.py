import logging

logger = logging.getLogger(__name__)


def handle_ws_sensors_events(message_type, message_data):
    if message_type == "<todo>":  # TODO: remove after the first element is added
        handle_todo_message(message_data)


# TODO: remove todo message below
def handle_todo_message(message_data):
    logger.debug(f'received data for todo message data: {message_data}')
