from enum import Enum


class SensorType(Enum):
    DOORS = 'doors'
    LEAK = 'leak'
    PLUG = 'plug'
    RELAY = 'relay'
    MOTION = 'motion'
    VALVE = 'valve'


SENSOR_TYPE_CHOICES = (
    (SensorType.DOORS.value, 'Doors'),
    (SensorType.LEAK.value, 'Leak'),
    (SensorType.PLUG.value, 'Plug'),
    (SensorType.RELAY.value, 'Relay'),
    (SensorType.MOTION.value, 'Motion'),
    (SensorType.VALVE.value, 'Valve'),
)
