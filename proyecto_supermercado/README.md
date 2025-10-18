Proyecto: Gestión de inventario — Django (frontend) + Flask (API)

Instrucciones rápidas:

1) Instalar dependencias para Flask (desde la carpeta flask_api):
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   python app.py
   Flask correrá en http://127.0.0.1:5000

2) Instalar dependencias para Django (desde la carpeta django_frontend):
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py runserver 8000
   Django correrá en http://127.0.0.1:8000

Asegúrate de levantar primero Flask antes de usar las vistas de Django.
