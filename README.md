# house-control-website
Provides backend and frontend functionality for house control website

# RabbitMQ management
1. On windows open "RabbitMQ command prompt" and run:
rabbitmq-plugins.bat enable rabbitmq_management

2. Visit localhost:15672

# Celery management
celery -A core worker -l info --pool=solo