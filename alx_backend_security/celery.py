import os
from celery import Celery

# setting the default django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'alx_backend_security.settings')
app = Celery('alx_backend_security')

app.autodiscover_tasks() # load task modules from all reggistered app configs

