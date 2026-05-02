# Glenigan Project API Backend

A robust REST API built with Python and Flask to serve construction project data. This implementation follows senior-level engineering standards, prioritizing maintainability, observability, and safety.

## 🚀 Quick Start

### 1. Environment Setup
Ensure you have Python 3.13+ installed.

```bash
# Create a virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate  # Linux/macOS
# or venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

### 2. Run the Application
The application uses a factory pattern. You can start the server using the entry point:

```bash
python3 app/run.py
```
The API will be available at `http://localhost:5000/api/projects`.

---

## 🏗 Architectural Choices

### 1. Repository Pattern (`app/repository.py`)
Decouples the data access logic from the web layer. This makes the code more testable and allows for easier transitions if the underlying database technology changes.

### 2. Factory Pattern (`app/__init__.py`)
Uses `create_app()` to initialize the Flask instance. This is a best practice that avoids circular imports and makes it easier to run multiple instances (e.g., for testing).

### 3. Schema Enforcement (`app/schemas.py`)
Uses **Marshmallow** for both input validation (request args) and output serialization. This ensures the API strictly adheres to the required JSON structure and prevents "over-posting" or leaking internal database fields.

### 4. Centralized Error Handling (`app/errors.py`)
Implements global error handlers to ensure the API always returns JSON. It includes specific logic to sanitize database errors, preventing internal schema or file path leakage to the client while logging full tracebacks for developers.

---

## 🛠 Assumptions & Trade-offs

### Assumptions
- **Data Volume:** While the current dataset is small, I have assumed a "growth" mindset and kept a hard limit of 10,000 records on non-paginated queries to prevent memory exhaustion in production.
- **SQLite Persistence:** Assumed the provided `glenigan_fs.db` is the source of truth and located in the project root.
- **Area Filtering:** Assumed that a project can belong to multiple areas based on the `project_area_map` table structure.

### Trade-offs
- **SQLite vs. PostgreSQL:** SQLite was used as requested for ease of portability. In a high-concurrency production environment, I would recommend a move to PostgreSQL for better locking and scalability.
- **ORM vs. Raw SQL:** Used SQLAlchemy for its security against SQL injection and ease of maintainability. For extreme performance bottlenecks, specific queries could be optimized with raw SQL if necessary.
- **Hard Limit vs. Streaming:** Opted for a hard limit of 10k records. For truly "all" records in a massive dataset, a streaming response or mandatory pagination would be a safer senior-level choice.

---

## 🧪 Testing

You can verify the API behavior using `curl`:

```bash
# Basic fetch
curl http://localhost:5000/api/projects

# Filtering by area
curl "http://localhost:5000/api/projects?area=Manchester"

# Search by keyword
curl "http://localhost:5000/api/projects?keyword=Road"

# Pagination
curl "http://localhost:5000/api/projects?page=1&per_page=5"
```

## 📝 Error Handling Examples
- **400 Bad Request:** Try `?page=0` or `?page=abc`.
- **404 Not Found:** Try hitting an invalid endpoint like `/api/unknown`.
- **500 Internal Error:** If the database file is missing or corrupted, the API will return a sanitized JSON error and log the details to the console.
