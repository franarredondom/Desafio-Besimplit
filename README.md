# 🧩 Desafío Técnico – Besimplit

## ⚙️ Instrucciones para correr el proyecto (setup)

1. Clonar el repositorio:
```bash
git clone https://github.com/franarredondom/Desafio-Besimplit.git
cd Desafio-Besimplit
Crear entorno virtual e instalar dependencias:

bash
Copiar código
python -m venv venv
source venv/Scripts/activate   # En Windows PowerShell: venv\Scripts\Activate.ps1
pip install -r requirements.txt
Ejecutar migraciones y cargar datos de prueba:

bash
Copiar código
python manage.py migrate
python manage.py seed_tasks
Iniciar el servidor:

bash
Copiar código
python manage.py runserver
App principal: http://127.0.0.1:8000/
API: http://127.0.0.1:8000/api/tasks/

🧠 Decisiones técnicas
Opté por una versión funcional, simple y ordenada, centrada en cumplir los requerimientos técnicos del desafío:

Django con su ORM y SQLite para la persistencia.

HTMX para manejar el CRUD sin recargar la página.

Tailwind CSS vía CDN para mantener un diseño limpio y rápido de implementar.

Un único modelo Task con los campos solicitados.

Un comando seed_tasks para generar tareas de ejemplo.

Me enfoqué en la estructura técnica y la funcionalidad antes que en el diseño visual avanzado.

⚖️ Trade-offs
No incluí autenticación ni manejo de usuarios, ya que no era parte del alcance.

La interfaz es sencilla, priorizando claridad y usabilidad.

Tailwind se cargó desde CDN para simplificar la configuración.

Los tests cubren lo básico (modelo y API), sin extenderse a vistas.

💡 Qué mejoraría con más tiempo
Con más tiempo habría:

Incorporado un diseño más elaborado y moderno.

Agregado paginación, filtros y búsqueda con HTMX.

Mejorado la cobertura de tests.

Implementado autenticación básica por usuario.

Desplegado el proyecto con Docker.

🧪 Tests
Se ejecutan con:

bash
Copiar código
python manage.py test
Todos los tests básicos pasan correctamente ✅

Francisca Arredondo Muñoz
📧 fran.arredondom@gmail.com
💻 GitHub
