# TODO List (Plantilla Base para Proyectos Python)

Esta plantilla está pensada para que un desarrollador junior tenga lo mínimo necesario y, al mismo tiempo, contemple buenas prácticas que usan desarrolladores senior.

---

## ✅ 1) Entorno + Dependencias

- [ ] Crear/activar entorno virtual (venv / conda / pipx)
- [ ] Usar `pyproject.toml` (o `requirements.txt`) para listar dependencias
- [ ] Fijar versiones (semver/pin) para reproducibilidad
- [ ] Configurar `.gitignore` (Python, IDEs, entornos virtuales)

## 🧰 2) Calidad de Código (Estilo + Análisis)

- [ ] Configurar formateador (black, isort)
- [ ] Añadir linter (flake8, pylint, ruff)
- [ ] Añadir type hints y `mypy` o `pyright` (básico)
- [ ] Añadir logging estructurado (módulo `logging`)

## 🧱 3) Estructura del Proyecto

- [ ] Crear carpetas principales (por ejemplo: `src/`, `tests/`, `docs/`, `scripts/`)
- [ ] Poner `__init__.py` cuando sea necesario para que Python reconozca paquetes
- [ ] Definir la arquitectura mínima (ej. core/domain, application, infrastructure, presentation)

## 🧠 4) Lógica y Diseño (Buen Punto de Partida)

- [ ] Definir y documentar responsabilidades de cada capa
- [ ] Usar interfaces/abstract base classes para dependencias externas (repositorios, servicios)
- [ ] Seguir principios SOLID (Responsabilidad única, Inversión de dependencias, etc.)

## 🧪 5) Pruebas (Lo Más Importante)

- [ ] Elegir framework de pruebas (pytest recomendado)
- [ ] Escribir pruebas unitarias para negocio y utilidades
- [ ] Añadir pruebas de integración básicas (DB, API)
- [ ] Configurar ejecución automatizada (CI) al hacer PR/merge

## 📦 6) Persistencia y Configuración

- [ ] Elegir base de datos simple (SQLite para empezar)
- [ ] Implementar capa de acceso a datos (repositorios/DAO)
- [ ] Usar configuración centralizada (variables de entorno + settings)
- [ ] Documentar cómo inicializar la DB y aplicar migraciones (si aplica)

## 🌐 7) Interfaz / Entrada y Salida

- [ ] Definir cómo se usa el proyecto (CLI, API, scripts)
- [ ] Implementar un punto de entrada claro (`main.py`, `cli/`, `app/`)
- [ ] Documentar ejemplos de uso mínimos

## 🚀 8) Desarrollo y Despliegue (Básico)

- [ ] Crear scripts de ayuda para ejecutar el proyecto (bash/batch)
- [ ] Añadir CI mínimo (GitHub Actions, GitLab CI, etc.)
- [ ] Añadir chequeos automáticos: tests, lint, formatting

## 📚 9) Documentación (Fundamental)

- [ ] Explicar cómo ejecutar el proyecto localmente (setup + run)
- [ ] Documentar el flujo de datos/arquitectura (breve y visual)
- [ ] Incluir ejemplos simples (API request, comando CLI)
- [ ] Añadir notas de estilo y convenciones en el README

---

## 🛠️ 10) Tareas específicas para este proyecto (Clean Architecture Python)

### ✅ Core y Lógica

- [ ] Añadir más casos de uso (read, update, delete) en `core/usecases/`
- [ ] Añadir pruebas unitarias para cada caso de uso

### ✅ Infrastructure

- [ ] Mejorar configuración de SQLite (usar `DATABASE_URL` y `Settings`)
- [ ] Añadir migraciones o setup de esquema (como `alembic` / script de creación)
- [ ] Añadir implementación alternativa (ej. repositorio en memoria para tests)

### ✅ Presentation

- [ ] Usar modelos Pydantic para validación de entrada (FastAPI)
- [ ] Añadir endpoints de listado/obtener/actualizar/eliminar
- [ ] Añadir dependencias de FastAPI para inyectar repositorio/config
- [ ] Mejorar CLI para permitir operaciones CRUD completas

### ✅ Tests y CI

- [ ] Añadir pruebas de integración para API (FastAPI TestClient)
- [ ] Añadir pipeline mínimo de CI (GitHub Actions) que ejecute `pytest` y `flake8`

### ✅ Documentación + Ejecución

- [ ] Documentar flujo para ejecutar localmente (API + CLI)
- [ ] Documentar cómo cambiar del repositorio SQLite a otro (Postgres, etc.)

---

### Uso rápido

1. Copia este archivo a tu nuevo proyecto.
2. Ajusta secciones según el alcance real.
3. Marca cada ítem conforme lo implementas.
4. Deja solo lo necesario para mantener el proyecto limpio y sostenible.
