# Create your models here.
from django.db import models
from sensors.constants import SENSOR_TYPE_CHOICES


class Sensor(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=120)
    battery = models.IntegerField(default=100)
    tamper = models.BooleanField(default=False)
    mac = models.CharField(max_length=12)
    uptodate = models.BooleanField(default=True)

    # sensor is turned on/off by user
    on = models.BooleanField(default=True)

    # sensor is connected to the Tablet
    connected = models.BooleanField(default=False)

    type = models.CharField(max_length=10, choices=SENSOR_TYPE_CHOICES)
