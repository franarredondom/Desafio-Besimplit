# 🧩 Desafío Técnico – Besimplit

Este proyecto consiste en una aplicación web desarrollada con **Django**, enfocada en la **gestión de tareas (CRUD)** utilizando **HTMX** para lograr una experiencia dinámica sin recargar la página. Se buscó cumplir de forma ordenada y funcional los requerimientos técnicos del desafío.

## 🚀 Instalación y Configuración

Sigue estos pasos para instalar y ejecutar el proyecto en tu entorno local.

### 📌 Prerrequisitos
Asegúrate de tener instalados los siguientes programas:
- [Python 3.10+](https://www.python.org/downloads/)
- [Git](https://git-scm.com/)
- [Pip](https://pip.pypa.io/en/stable/)

### 🔧 Instalación

1. **Clona el repositorio**
   ~~~bash
   git clone https://github.com/franarredondom/Desafio-Besimplit.git
   cd Desafio-Besimplit
   ~~~

2. **Crea un entorno virtual e instala dependencias**
   ~~~bash
   python -m venv venv
   source venv/Scripts/activate   # En Windows PowerShell: venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ~~~

3. **Ejecuta las migraciones y carga datos de ejemplo**
   ~~~bash
   python manage.py migrate
   python.manage.py seed_tasks
   ~~~

4. **Inicia el servidor**
   ~~~bash
   python manage.py runserver
   ~~~

La aplicación quedará disponible en:
- 📍 App → http://127.0.0.1:8000/
- 📍 API → http://127.0.0.1:8000/api/tasks/

## 📂 Estructura del Proyecto
~~~text
📂 Desafio-Besimplit
 ┣ 📂 core              # Configuración principal del proyecto Django
 ┣ 📂 tasks             # App con modelos, vistas y templates del CRUD
 ┣ 📂 templates         # HTML con HTMX
 ┣ manage.py            # Comandos de Django
 ┣ requirements.txt     # Dependencias
 ┗ README.md            # Documentación
~~~

## 🧠 Decisiones Técnicas
- **Django + SQLite** para backend y persistencia.
- **HTMX** para CRUD sin recarga.
- **Tailwind CSS (CDN)** para un diseño simple y rápido.
- Modelo único **Task** con los campos requeridos.
- Comando **seed_tasks** para poblar datos de ejemplo.
> Enfoque: priorizar funcionalidad y claridad del código sobre el look & feel avanzado.

## ⚖️ Trade-offs
- Sin autenticación/usuarios (fuera de alcance).
- Interfaz básica pero clara.
- Tailwind por **CDN** para agilizar el setup.
- Tests centrados en lo esencial (modelo y API).

## 💡 Mejoras Futuras
- UI más elaborada.
- Paginación, filtros y búsqueda con HTMX.
- Más cobertura de tests y validaciones.
- Autenticación básica.
- Despliegue con **Docker**.

## 🧪 Tests
Para ejecutar pruebas:
~~~bash
python manage.py test
~~~
✅ Todos los tests básicos pasan correctamente.

## 👩‍💻 Autora
**Francisca Arredondo Muñoz**  
📧 fran.arredondom@gmail.com  
💻 GitHub: https://github.com/franarredondom
