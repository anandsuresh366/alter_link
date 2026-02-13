"""
WSGI config for unique_link_generator project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/wsgi/
"""

import os
import sys

# Add your project directory to the Python path
project_home = '/home/anand2021/unique_link_generator'  # <-- change to your path
if project_home not in sys.path:
    sys.path.append(project_home)

# Set environment variable for Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'unique_link_generator.settings')

# Activate your virtual environment
activate_env = '/home/anand2021/myenv/bin/activate_this.py'  # <-- change to your venv path
with open(activate_env) as file_:
    exec(file_.read(), dict(__file__=activate_env))

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
