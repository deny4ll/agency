# Travel Budget Agent - UI

Instalación y ejecución rápida:

1) Crear/activar el entorno virtual (recomendado):

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2) Instalar dependencias:

```bash
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt
```

3) Ejecutar la app:

```bash
uvicorn main:app --reload --port 8000
```

4) Abrir en el navegador:

```
http://localhost:8000/
```

Si tu instalación de `python3` no está asociada con el `pip` que usas, usa el ejecutable absoluto:

```bash
/opt/homebrew/bin/python3 -m pip install -r requirements.txt
/opt/homebrew/bin/python3 -m uvicorn main:app --reload --port 8000
```
# agency
# agency
