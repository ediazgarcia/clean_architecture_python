# Clean Architecture Python Template

Este proyecto es una plantilla para implementar Clean Architecture en Python. Está diseñado para ser fácil de entender incluso para desarrolladores junior.

## Estructura del Proyecto

La arquitectura se divide en las siguientes capas:

### Core

- **entities/**: Contiene las entidades de negocio (modelos de dominio).
- **usecases/**: Lógica de negocio pura, independiente de frameworks.
- **repositories/**: Interfaces para acceso a datos.
- **exceptions/**: Excepciones personalizadas del dominio.

### Application

- **services/**: Servicios de aplicación que coordinan use cases.
- **dtos/**: Objetos de transferencia de datos.

### Infrastructure

- **repositories/**: Implementaciones concretas de repositorios (ej. base de datos).
- **services/**: Servicios externos (ej. APIs, email).
- **config/**: Configuraciones de la aplicación.

### Presentation

- **api/**: Controladores para APIs REST.
- **web/**: Controladores para interfaces web.
- **cli/**: Interfaces de línea de comandos.

### Tests

- **unit/**: Pruebas unitarias.
- **integration/**: Pruebas de integración.
- **fixtures/**: Datos de prueba.

## Principios

- **Dependencias hacia adentro**: Las capas externas dependen de las internas, no al revés.
- **Inversión de dependencias**: Interfaces en core, implementaciones en infrastructure.
- **Separación de responsabilidades**: Cada capa tiene una responsabilidad clara.

## Explicación Paso a Paso de Cómo Funciona la Arquitectura

Imagina que quieres crear una aplicación para gestionar usuarios. Vamos a ver cómo fluye la información a través de las capas:

### 1. **Core Layer (El Corazón de la Aplicación)**

Esta es la parte más importante. Aquí está la lógica de negocio pura, sin depender de bases de datos o frameworks.

#### Entities (Entidades)

- **Qué es**: Representan los objetos principales de tu negocio (como un Usuario).
- **Para qué sirve**: Definir qué datos tiene cada objeto y reglas básicas.
- **Ejemplo**: Un `User` tiene `id`, `name`, `email`. Tiene un método `is_valid()` para verificar si los datos son correctos.
- **Tecnologías**: Solo Python básico (dataclasses, typing).

#### Use Cases (Casos de Uso)

- **Qué es**: La lógica específica de cada acción que puede hacer el usuario.
- **Para qué sirve**: Contiene las reglas de negocio. Por ejemplo, "cómo crear un usuario".
- **Ejemplo**: `CreateUserUseCase` recibe `name` y `email`, valida los datos, y guarda el usuario usando un repositorio.
- **Tecnologías**: Python puro, sin frameworks externos.

#### Repositories (Interfaces)

- **Qué es**: Contratos que definen cómo acceder a los datos.
- **Para qué sirve**: Especificar qué operaciones de datos necesita la aplicación (guardar, buscar, etc.).
- **Ejemplo**: `UserRepository` define métodos como `save(user)`, `get_by_id(id)`, `get_all()`.
- **Tecnologías**: Interfaces abstractas (ABC), sin implementaciones concretas.

#### Exceptions (Excepciones)

- **Qué es**: Errores específicos del dominio.
- **Para qué sirve**: Manejar errores de negocio de forma clara.
- **Ejemplo**: `DomainError` para errores relacionados con las reglas de negocio.

### 2. **Application Layer (Servicios de Aplicación)**

Esta capa coordina las diferentes partes de la aplicación.

#### Services (Servicios)

- **Qué es**: Clases que usan los use cases para hacer tareas complejas.
- **Para qué sirve**: Coordinar múltiples use cases o manejar transacciones.
- **Ejemplo**: `UserService` usa `CreateUserUseCase` para crear usuarios.
- **Tecnologías**: Python básico, coordina otras clases.

#### DTOs (Data Transfer Objects)

- **Qué es**: Objetos simples para pasar datos entre capas.
- **Para qué sirve**: Evitar exponer las entidades internas a las capas externas.
- **Ejemplo**: `UserDTO` tiene los mismos campos que `User` pero es más simple.

### 3. **Infrastructure Layer (Implementaciones Externas)**

Aquí están las cosas que cambian según el entorno (desarrollo, producción, etc.).

#### Repositories (Implementaciones)

- **Qué es**: El código real que habla con la base de datos.
- **Para qué sirve**: Guardar y recuperar datos de forma persistente.
- **Ejemplo**: `SQLiteUserRepository` usa SQLite para guardar usuarios en una tabla.
- **Tecnologías**: SQLite (viene con Python), SQL queries.

#### Services (Servicios Externos)

- **Qué es**: Conexiones a servicios externos (emails, APIs, etc.).
- **Para qué sirve**: Enviar emails, llamar APIs externas, etc.
- **Ejemplo**: `ConsoleEmailService` simula envío de emails imprimiendo en consola.
- **Tecnologías**: Librerías como smtplib, requests, etc.

#### Config (Configuraciones)

- **Qué es**: Variables de configuración.
- **Para qué sirve**: Cambiar comportamiento según el entorno.
- **Ejemplo**: `Settings` carga variables de entorno como `DEBUG`, `DATABASE_URL`.
- **Tecnologías**: `os` module para variables de entorno.

### 4. **Presentation Layer (Interfaces de Usuario)**

Esta es la "cara" de la aplicación, lo que ven los usuarios.

#### API (REST API)

- **Qué es**: Endpoints HTTP para que otras aplicaciones se conecten.
- **Para qué sirve**: Permitir que apps móviles o web usen tu lógica.
- **Ejemplo**: Endpoint `POST /users` que recibe JSON y crea un usuario.
- **Tecnologías**: FastAPI (framework web), Pydantic para validación.

#### CLI (Command Line Interface)

- **Qué es**: Comandos que se ejecutan en la terminal.
- **Para qué sirve**: Para administradores o scripts automatizados.
- **Ejemplo**: Comando `create-user --name Juan --email juan@example.com`.
- **Tecnologías**: Click (librería para CLIs).

#### Web (Interfaz Web)

- **Qué es**: Páginas web para usuarios finales.
- **Para qué sirve**: Interfaz gráfica en el navegador.
- **Ejemplo**: Formulario HTML para crear usuarios.
- **Tecnologías**: Flask, Django, o similares.

### 5. **Tests (Pruebas)**

#### Unit (Unitarias)

- **Qué es**: Pruebas que verifican partes pequeñas del código.
- **Para qué sirve**: Asegurar que cada función/clase funciona correctamente.
- **Ejemplo**: Probar que `CreateUserUseCase` crea usuarios válidos y rechaza inválidos.
- **Tecnologías**: pytest, unittest.

#### Integration (De Integración)

- **Qué es**: Pruebas que verifican cómo trabajan juntas las partes.
- **Para qué sirve**: Asegurar que las capas se comunican bien.
- **Ejemplo**: Probar que API + Servicio + Repositorio funcionan juntos.

#### Fixtures (Datos de Prueba)

- **Qué es**: Datos de ejemplo para las pruebas.
- **Para qué sirve**: Tener datos consistentes para probar.

## Flujo de Ejecución Paso a Paso

1. **Usuario hace una petición** (ej. desde CLI: `create-user --name Juan --email juan@example.com`)

2. **Presentation Layer recibe la petición**
   - CLI parsea los argumentos usando Click
   - Llama al `UserService`

3. **Application Layer coordina**
   - `UserService` ejecuta el `CreateUserUseCase`

4. **Core Layer ejecuta lógica de negocio**
   - `CreateUserUseCase` valida los datos
   - Crea un `User` entity
   - Llama al `UserRepository` para guardar

5. **Infrastructure Layer persiste los datos**
   - `SQLiteUserRepository` ejecuta SQL INSERT en la base de datos
   - Guarda el usuario en la tabla `users`

6. **Respuesta vuelve hacia arriba**
   - Cada capa devuelve el resultado hasta llegar al usuario

## Tecnologías Usadas

- **Python**: Lenguaje principal
- **SQLite**: Base de datos ligera (viene con Python)
- **FastAPI**: Para APIs REST
- **Click**: Para interfaces de línea de comandos
- **pytest**: Para pruebas
- **dataclasses**: Para entidades simples
- **typing**: Para type hints

## Cómo usar

1. Clona este repositorio.
2. Instala dependencias: `pip install -r requirements.txt`
3. Ejecuta pruebas: `pytest`
4. Para CLI: `python -m src.presentation.cli.main create-user --name "Juan" --email "juan@example.com"`
5. Para API: Ejecuta `uvicorn src.presentation.api.user_controller:router --reload` y ve a <http://localhost:8000/docs>

## Base de Datos SQLite

Este proyecto usa SQLite como base de datos porque:

- **Fácil de usar**: No requiere instalar servidor separado
- **Archivos planos**: Los datos se guardan en un archivo `.db`
- **SQL estándar**: Puedes usar queries SQL normales
- **Perfecto para principiantes**: No necesitas configurar conexiones complejas

La tabla `users` se crea automáticamente con:

- `id`: Identificador único (autoincremental)
- `name`: Nombre del usuario
- `email`: Email único

## Diagrama

[Presentation] -> [Application] -> [Core] <- [Infrastructure]
     |               |              |            |
    API            Services      Entities    Repositories
   Web              DTOs        Use Cases   SQLite DB
   CLI                           Exceptions  Email Service

## Contribuir

Sigue los principios de Clean Architecture al agregar código. Recuerda: las dependencias van hacia adentro, del Presentation al Core.
# clean_architecture_python
