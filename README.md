# API de Temperaturas de Ciudades (Weather API)

Este proyecto es una API RESTful construida con **Django** y **Django REST Framework (DRF)**. Su propósito fundamental es gestionar los registros de clima o temperaturas asociadas a diversas ciudades, permitiendo la creación, lectura, actualización y eliminación sistemática de estos datos.

Este documento fue diseñado para que cualquier nuevo desarrollador comprenda instantáneamente qué hace este sistema y cómo interactúan sus partes internamente.

## Tecnologías Utilizadas

- **Python 3**
- **Django 4.2+:** Para la estructura base, mapeo relacional de objetos (ORM) y administración.
- **Django REST Framework (DRF):** Para convertir los modelos en una robusta API con endpoints JSON.
- **Coverage:** Para medir la exhaustividad empírica de las pruebas unitarias creadas.

## Estructura del Proyecto

El sistema se divide de manera orgánica en dos módulos vitales:

1. `weather_api/` **(Configuración Principal o CORE):**
   Actúa como el núcleo central. Contiene las definiciones base del proyecto (`settings.py`) y funciona como el enrutador primario que une e indexa todas las sub-aplicaciones (`urls.py`).

2. `temperatures/` **(Aplicación secundaria):**
   Aquí es donde reside absolutamente toda la lógica de negocio, orientada estrictamente al manejo de operaciones sobre los datos e información del clima.

---

## Arquitectura y Lógica de Construcción Interna

El flujo de información hacia el cliente sigue el patrón MVC que provee el framework en conjunto a las características serializadas que ofrece su librería REST.

### 1. El Molde de Datos (`models.py`)
Toda la información persiste gracias al modelo denominado `CityTemperature`. Posee una conformación directa de atributos:
- **`city`**: Registra el nombre del territorio o ciudad. Se utiliza el parámetro *`unique=True`* para evitar redundancias de una misma locación duplicada en base de datos.
- **`temperature`**: En lugar de formatos flotantes impredecibles, utiliza instancias Decimales (*`DecimalField`*), lo que garantiza precisión y previene corrupciones matemáticas sin generar auto-redondeos imprecisos. 
- **`last_updated`**: Refleja siempre la ultimísima constancia en que alguna iteración logró editar el registro (*`auto_now=True`* automatiza esto sin que el desarrollador modifique a mano cada hora de guardado).

### 2. Conversión Constante (`serializers.py`)
DRF emplea la clase `CityTemperatureSerializer` para actuar como intérprete natural. Este componente transforma eficientemente los extractos extraídos de la base de datos a matrices de datos universalmente leídas (JSON). En modo inverso (cuando es el cliente quien envía la petición), valida meticulosamente que los datos contengan todo el esqueleto requerido antes de permitir su grabado interior.

### 3. Inteligencia y End-Points (`views.py` & `urls.py`)
En orden de conseguir escalabilidad a base de poco código mantenible, el set de desarrollo aprovecha el poder del **`ModelViewSet`** acoplado al objeto auto-genérico **`DefaultRouter`**. 
Esta fusión descarta y omite toda la lógica escrita laboriosamente, resultando automáticamente en las siguientes ramificaciones o rutas:

| Tipo | END-POINT | Acción generada en servidor |
| :---: | :--- | :--- |
| **GET** | `/api/temperatures/` | Retorna o emite la nómina total de ciudades registradas. |
| **POST** | `/api/temperatures/` | Faculta encolar el nuevo almacenamiento de una locación. |
| **GET** | `/api/temperatures/{id}/` | Detalla rigurosamente un elemento partiendo desde el parámetro ID consultado. |
| **PUT** | `/api/temperatures/{id}/` | Interviene o re-escribe el cuerpo de un registro ya consumado en la base de datos si cambiaron las temperaturas. |
| **DELETE** | `/api/temperatures/{id}/` | Liquida y finaliza la vida del clima dictado por el ID. |

---

## Estándares de Seguridad y Permisos

La interrupción y preservación íntegra de la base de datos recae inherentemente bajo el esquema de seguridad regido por una autenticación modular por firma criptográfica basada en *Tokens* (`TokenAuthentication`).

Al modelado de las vistas, se impuso de manera global y asertiva la regla estricta: `IsAuthenticatedOrReadOnly`.

- **Públicos y Visitantes:** Cualquier llamado dictaminado por verbo **`GET`** (leer o detallar) surte a todo público masivamente sin barreras o necesidad de autenticidad formal.
- **Administradores Autenticados:** Opuestamente, lograr alterar las secuencias (llamadas **`POST`**, **`PUT`** y/o **`DELETE`**) es estrictamente refutado por el código 401 Unauthorized de HTTP a no ser de que dicho cliente provea de sus llaves de cabecera (*Headers*) conformantes de la variable `Authorization: Token <su_identidad_hash>`. 

---

## Pruebas Automatizadas y Cobertura (`tests.py`)

El proyecto cuenta con pruebas automatizadas (tests) que verifican que todas las reglas de negocio y los permisos funcionen correctamente.

Se ha alcanzado **una cobertura de código superior al 98%**. Es posible ejecutar estas pruebas de manera independiente mediante los siguientes comandos:

1. **Ejecución del entorno de pruebas:**
   ```bash
   coverage run manage.py test
   ```
2. **Generación del resumen estadístico:**
   ```bash
   coverage report
   ```

---

## Guía Paso a Paso para Iniciar el Proyecto

Para desplegar y ejecutar este proyecto por primera vez en un entorno local, se recomienda seguir rigurosamente los siguientes pasos:

### 1. Clonar y ubicar el proyecto
Se debe abrir la consola (Terminal) y asegurar que el directorio de trabajo se encuentre dentro de la carpeta principal del proyecto (donde reside el archivo `manage.py`).

### 2. Crear y activar el entorno virtual
El entorno virtual aísla la instalación para evitar conflictos de dependencias con otros proyectos:

- Comando para generar el entorno:
  ```bash
  python -m venv .venv
  ```
- **Activación del entorno** (dependiendo del sistema operativo y consola):
  - En **Windows (PowerShell)**: `.\.venv\Scripts\Activate.ps1`
  - En **Git Bash** o **Linux/Mac**: `source .venv/Scripts/activate`

  *(Se visualizará el prefijo `(.venv)` a la izquierda de la terminal al activarse exitosamente).*

### 3. Instalar dependencias
Con el entorno activo, se procede a instalar todas las librerías exigidas:
```bash
pip install -r requirements.txt
```

### 4. Preparar la Base de Datos
Se debe indicar al motor que procese las migraciones para estructurar la base de datos:
```bash
python manage.py migrate
```

### 5. Iniciar el Servidor de Prueba
Finalmente, se enciende la maquinaria de desarrollo y se verifica la conexión mediante:
```bash
python manage.py runserver
```

Una vez que el servidor reporte estar corriendo (*Starting development server at...*), se ingresa mediante cualquier navegador web al enlace local:
👉 `http://127.0.0.1:8000/api/temperatures/`

---

## 📄 Documentación de la API (Swagger)

Este proyecto incluye documentación automática interactiva generada con **drf-yasg** (OpenAPI/Swagger). Esto permite explorar y probar todos los endpoints directamente desde el navegador.

### Acceder a la Documentación

| Interfaz | URL | Descripción |
|----------|-----|-------------|
| **Swagger UI** | `http://127.0.0.1:8000/swagger/` | Interfaz visual interactiva para explorar y probar endpoints |
| **ReDoc** | `http://127.0.0.1:8000/redoc/` | Documentación limpia y legible en formato web |
| **Schema JSON** | `http://127.0.0.1:8000/swagger/?format=openapi` | Esquema OpenAPI en formato JSON crudo |

### Autenticación en Swagger y Generación de Token

Para probar los endpoints que requieren autenticación protegida (POST, PUT, DELETE), el sistema solicita una validación basada en Tokens. Para obtener uno y asignarlo al manual interactivo, el evaluador o usuario debe realizar lo siguiente:

1. **Creación de usuario:** Si la base de datos es nueva, primero se debe crear un superusuario en la terminal utilizando el comando `python manage.py createsuperuser` e ingresando las credenciales (por ejemplo: usuario `admin`, clave `admin123`).
2. **Obtención del Token:** Se puede obtener el hash de validación (Token) realizando una petición `POST` al endpoint `/api-token-auth/`, suministrando el `username` y `password` recién creados en el Payload JSON. *(Nota: Esta petición de prueba para adquirir el token también se puede efectuar desde la misma interfaz Swagger en el bloque de auth o usando herramientas como Postman).*
3. **Inyección en Swagger:**
   - Se debe hacer clic en el botón **"Authorize"** en la parte superior derecha de la interfaz Swagger UI.
   - En el cuadro de diálogo, resulta obligatorio ingresar la palabra "Token", seguida de un único espacio y el hash devuelto en el paso anterior.
   - Ejemplo referencial: `Token c8b86bbeb171550552264b84bab01ae122e51a98`
   - Para confirmar, se hace clic en el botón de autorización y se cierra la pestaña para poder probar los métodos de escritura en la API.

### Capturas de Pantalla

A continuación se muestran las diversas operaciones y comprobaciones capturadas directamente desde la interfaz generada:

![Interfaz Swagger (Frontend)](docs/forntend%20con%20swagger.jpg)
*Vista general inicial con todos los endpoints (Frontend de Swagger).*

![Estado 401 No Autorizado](docs/Estado%20401.jpg)
*Prueba de protección de la API (Retorna 401 cuando no se proveen credenciales).*

![Autorización por Token](docs/Autorización%20por%20token.jpg)
*Proceso de autorización exitosa inyectando el token de seguridad creado.*

![Creación de Registro](docs/Creación%20de%20registro.jpg)
*Método POST exitoso almacenando una nueva temperatura.*

![Consulta de Registros](docs/consulta%20de%20registros.jpg)
*Lectura masiva (GET) del catálogo de ciudades guardadas.*

![Consulta por ID](docs/consulta%20por%20id.jpg)
*Búsqueda específica (GET) detallando un único identificador.*

![Modificación Completa y Parcial](docs/modificación%20de%20registro.jpg)
*Manejo de actualizaciones PUT y/o PATCH en el sistema.*

![Eliminado de Registros](docs/Eliminación%20de%20registro.jpg)
*Baja o borrado permanente de una locación (DELETE).*
