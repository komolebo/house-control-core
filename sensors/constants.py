from enum import Enum


class SensorType(Enum):
    DOORS = 'doors'
    LEAK = 'leak'
    PLUG = 'plug'
    RELAY = 'relay'
    MOTION = 'motion'
    VALVE = 'valve'


SENSOR_TYPE_CHOICES = (
    (SensorType.DOORS, 'Doors'),
    (SensorType.LEAK, 'Leak'),
    (SensorType.PLUG, 'Plug'),
    (SensorType.RELAY, 'Relay'),
    (SensorType.MOTION, 'Motion'),
    (SensorType.VALVE, 'Valve'),
)
