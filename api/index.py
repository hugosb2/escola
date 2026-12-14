"""Entrypoint da Vercel Function (Fluid Compute).

A Vercel detecta o framework Django em `manage.py` e usa a aplicação WSGI
definida em `escola/wsgi.py`. Este módulo apenas a reexporta como `app`,
convenção esperada pelo runtime Python da Vercel.
"""

import os
import sys
from pathlib import Path

# Garante que o código do projeto (manage.py e apps) esteja no PYTHONPATH.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "escola.settings")

from escola.wsgi import application  # noqa: E402

# A Vercel procura por um dos nomes: app, application ou handler.
app = application
handler = application
