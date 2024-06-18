from django.contrib import admin
from .models import Sensor


class SensorAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'on', 'battery', 'mac', 'uptodate', 'tamper', 'connected', 'type')


# Register your models here.
admin.site.register(Sensor, SensorAdmin)
