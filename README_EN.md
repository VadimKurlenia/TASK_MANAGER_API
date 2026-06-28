# 🚀 Task Manager API (English)

An asynchronous RESTful API for managing tasks and tags, written in Python. The project is designed with a strong focus on clean architecture, security, and high database performance.

## 🛠 Tech Stack

* **Language:** Python 3.10+
* **Framework:** [aiohttp](https://docs.aiohttp.org/) (fully asynchronous web server)
* **Database:** SQLite (via the async driver `aiosqlite`)
* **Authentication:** JWT (JSON Web Tokens), `PyJWT`
* **Security:** Password hashing using `bcrypt`
* **Configuration:** Environment variables (`python-dotenv`)

## 🏗 Project Architecture

The project is built using the **Modular Monolith** pattern with a **Layered Architecture**. This ensures strict separation of concerns, ease of testing, and code maintainability.

Data flow is strictly top-down:
1. **Routes:** Maps URLs to specific handlers.
2. **Handlers (Controllers):** Receive HTTP requests, parse JSON, validate data (via Schemas), and return HTTP responses (200, 201, 404). No business logic is here.
3. **Services (Business Logic Layer):** Orchestrate processes, check access permissions, and coordinate various repositories.
4. **Repositories (Data Layer):** The only layer that interacts with SQL. Isolates database operations from the rest of the application.

## 🔐 Security & Authorization

The application implements a **Stateless Access Token** architecture:
* Upon login, the user receives a JWT valid for 60 minutes.
* The token contains `user_id` and `exp` (expiration time) and is signed with the `HS256` algorithm.
* User passwords are never stored in plain text (hashed via `bcrypt` with a unique salt per user).
* SQL injections are prevented by using parameterized database queries.
* IDOR (Insecure Direct Object Reference) attacks are blocked at the SQL level (strict resource owner `user_id` validation).

## 📁 Directory Structure

The project has a clear and predictable file organization corresponding to the layered architecture:

```text
task_manager_api/
├── app/
│   ├── main.py          # Entry point, server startup, and app initialization
│   ├── middlewares.py   # Middlewares (JWT validation, logging)
│   ├── errors.py        # Custom exceptions and global error handling
│   ├── config.py        # Settings and environment variables management
│   ├── routes.py        # URL routing registration
│   ├── handlers/        # HTTP request processing and response formatting
│   ├── services/        # Core business logic
│   ├── schemas/         # Input data validation (JSON) and response schemas
│   ├── repositories/    # Isolated SQL queries to the database
│   ├── db/              # SQLite connection setup and migrations
│   └── utils/           # Helper tools (token generation, hashing, dates)
│
├── .env                 # Local secrets (not in version control)
├── .gitignore           # Git ignore rules
├── requirements.txt     # Python dependencies
└── README.md            # Documentation
```

## 📡 API Endpoints

### Authentication
* `POST /auth/register` — Register a new user.
* `POST /auth/login` — Authenticate and receive a JWT.
* `GET /users/me` — Get current user information.

### Tasks
* `GET /tasks` — Get a list of tasks (supports `?status=` and `?priority=` parameters).
* `POST /tasks` — Create a new task.
* `PATCH /tasks/{task_id}` — Update a task.
* `DELETE /tasks/{task_id}` — Delete a task.

### Tags
* `GET /tags` — Get all tags for the current user.
* `POST /tags` — Create a new tag.
* `PATCH /tags/{tag_id}` — Update a tag.
* `DELETE /tags/{tag_id}` — Delete a tag (automatically unlinked from tasks).
* `POST /tasks/{task_id}/tags` — Link an existing tag to a task.
* `DELETE /tasks/{task_id}/tags/{tag_id}` — Unlink a tag from a task.

## ✨ Main Features

* **Task CRUD:** Create, read, update, and delete personal tasks.
* **Advanced Filtering:** Search tasks by status and priority, plus pagination (Limit/Offset).
* **Tag System (Many-to-Many):** * Full isolation (Multi-tenancy): each user has their own independent set of tags.
  * Secure linking and unlinking of tags to tasks.
  * Optimized SQL queries (`LEFT JOIN` + `GROUP_CONCAT`) to fetch tasks with an array of tags in a single DB pass.
* **Cascade Deletion:** Automatic cleanup of `task_tags` relations when a task or tag is deleted (`ON DELETE CASCADE`).

## 🚀 Quick Start (Local)

**1. Clone the repository:**
```bash
git clone [https://github.com/ВАШ_НИК/task_manager_api.git](https://github.com/ВАШ_НИК/task_manager_api.git)
cd task_manager_api
```

**2. Create and activate a virtual environment:**
```bash
python -m venv .venv
# For Windows:
.venv\Scripts\activate
# For Linux/macOS:
source .venv/bin/activate
```

**3. Install dependencies:**
```bash
pip install -r requirements.txt
```

**4. Set up environment variables:**
Create a `.env` file in the project root and add the following settings:
```env
JWT_SECRET=your_secure_random_key_min_32_chars
JWT_ALGORITHM=HS256
DB_PATH=task_manager.db
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

**5. Run the server:**
```bash
python main.py
```
*The server will start at `http://127.0.0.1:8080`. Upon the first run, the database and tables will be created automatically.*
