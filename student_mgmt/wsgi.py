"""
WSGI config for student_mgmt project.
"""

from __future__ import annotations

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "student_mgmt.settings")

application = get_wsgi_application()


