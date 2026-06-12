# Layered Architecture FastAPI Sandbox with SQLite Persistence

A decoupled RESTful API built on FastAPI designed to demonstrate structured separation of concerns, data validation enforcement, and relational persistence. 

Rather than relying on monolithic script files or ephemeral in-memory states, this codebase implements an industry-standard three-tier architecture: an **API Route Matrix**, an independent **Data Validation (DTO) Layer**, and an **Object-Relational Mapping (ORM)** system communicating with an embedded SQLite instance.

## System Architecture & Data Flow

The codebase isolates application components into distinct boundaries to optimize testability and maintainability:

* **Entry Point (`app/main.py`):** Configures application lifecycle hooks, mounts individual API routers, and initializes database schema compilation via SQLAlchemy metadata wrappers.
* **Routing Network (`app/routers/`):** Houses isolated resource endpoints. Utilizes FastAPI's dependency injection container (`Depends`) to securely inject transactional database sessions per request.
* **Data Validation (`app/schemas.py`):** Leverages Pydantic v2 data models to intercept, serialize, and validate incoming request payloads (Data Transfer Objects) before they reach the controller logic.
* **Persistence Layer (`app/models.py` & `database.py`):** Standardizes connection pools, context-manages transactional lifecycles, and defines declarative database models mapped to SQLite.

## 🛠️ Technology Manifest
* **Engine:** Python 3.10+
* **Framework Layer:** FastAPI (ASGI compliant)
* **Data Typing & Ingestion:** Pydantic v2
* **Database Driver / Engine:** SQLAlchemy ORM / SQLite

##  Local Deployment and Environment Execution

Ensure your local runtime environment is isolated before attempting initialization.

### 1. Repository Instantiation
```bash
git clone [https://github.com/YOUR_GITHUB_USERNAME/YOUR_REPOSITORY_NAME.git](https://github.com/YOUR_GITHUB_USERNAME/YOUR_REPOSITORY_NAME.git)
cd myfastapi_app