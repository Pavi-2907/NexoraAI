# NexoraAI

NexoraAI is an AI-powered assistant built using Python, FastAPI, and Groq. It provides intelligent responses to user questions and uses web search when current or recently updated information is required.

The project is being developed with a modular backend architecture, asynchronous database operations, and a foundation for secure, multi-user conversational AI.

## Current Features

### AI Integration

- AI-powered question answering using Groq.
- General knowledge and technical explanations.
- Intelligent classification to determine whether a question requires web search.
- Conditional web search using Groq Browser Search.
- Extraction of source URLs from search results.
- Structured API responses containing the question, answer, and sources.

### Database Foundation

- MySQL 8.0 database integration.
- SQLAlchemy 2.0 asynchronous ORM.
- Asynchronous MySQL connectivity using `asyncmy`.
- Centralized database connection and session management.
- Environment-based database configuration.
- Separate database accounts for application operations and schema migrations.
- Custom UUIDv7 implementation stored as MySQL `BINARY(16)`.

### Database Models

Three SQLAlchemy models have been implemented:

| Model | Responsibility |
|---|---|
| User | Represents a user account and stores username, email, password hash, account status, and timestamps. |
| Conversation | Represents a conversation owned by a user. |
| Message | Stores messages belonging to a conversation, including the message role, content, and creation timestamp. |

**Database Relationships**

- One user can have multiple conversations.
- Each conversation belongs to one user.
- One conversation can contain multiple messages.
- Each message belongs to one conversation.
- Message roles are restricted to `user` and `assistant`.

### Database Migrations

- Alembic configured for database schema management.
- SQLAlchemy model metadata connected to Alembic.
- Asynchronous MySQL migration configuration.
- Initial migration generated and successfully applied.
- Migration tracking through the `alembic_version` table.

**Current migration revision:** `f2f18a7f08e4`

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core programming language |
| FastAPI | Backend API framework |
| Groq | LLM API integration |
| Groq Browser Search | Retrieving current information |
| Uvicorn | ASGI application server |
| MySQL 8.0 | Relational database |
| SQLAlchemy 2.0 | ORM and asynchronous database operations |
| asyncmy | Asynchronous MySQL driver |
| Alembic | Database schema migrations |
| UUIDv7 | Unique identifiers for database records |
| python-dotenv | Environment variable management |

## Project Structure

```text
NexoraAI/
│
├── app/
│   │
│   ├── alembic/
│   │   ├── versions/
│   │   │   └── f2f18a7f08e4_create_users_conversations_and_messages.py
│   │   ├── env.py
│   │   ├── README
│   │   └── script.py.mako
│   │
│   ├── database/
│   │   ├── base.py
│   │   ├── connection.py
│   │   ├── migration_connection.py
│   │   ├── session.py
│   │   └── types.py
│   │
│   ├── models/
│   │   ├── user.py
│   │   ├── conversation.py
│   │   └── message.py
│   │
│   ├── endpoints/
│   │   └── text.py
│   │
│   ├── routers/
│   │   └── routes.py
│   │
│   ├── services/
│   │   └── llm_service.py
│   │
│   ├── .env
│   ├── .gitignore
│   ├── alembic.ini
│   ├── main.py
│   └── requirements.txt
│
├── planning.md
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Pavi-2907/NexoraAI.git
cd NexoraAI/app
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure MySQL

Install and start MySQL Server 8.0.

Create a database named `nexoraai`.

Configure separate MySQL accounts:

- **Application account:** Used for normal application database operations.
- **Migration account:** Used by Alembic to manage database schema changes.

Grant only the permissions required by each account.

### 6. Configure Environment Variables

Create a `.env` file inside the `app` directory.

Configure the following variables according to the application's environment configuration:

```env
# Groq Configuration
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b

# Database Configuration
DB_HOST=localhost
DB_PORT=3306
DB_NAME=nexoraai
DB_USER=your_application_database_user
DB_PASSWORD=your_application_database_password

# Database Migration Configuration
MIGRATION_DB_USER=your_migration_database_user
MIGRATION_DB_PASSWORD=your_migration_database_password
```

Replace the placeholder values with your local configuration.

**Security:** Never commit `.env` or expose API keys and database passwords in source code or GitHub. The repository uses `.gitignore` to exclude local environment files.

### 7. Apply Database Migrations

After configuring MySQL and the environment variables, run:

```bash
python -m alembic upgrade head
```

To check the current migration revision:

```bash
python -m alembic current
```

## Running the Application

Start the FastAPI application from the `app` directory:

```bash
uvicorn main:app --reload
```

Once the server starts:

- **API Base URL:** http://127.0.0.1:8000
- **Interactive API Documentation:** http://127.0.0.1:8000/docs

The `--reload` option automatically restarts the development server when code changes are detected.

## Development Roadmap

The next development stages are:

1. Implement secure user registration and authentication.
2. Introduce JWT-based authentication and authorization.
3. Implement conversation creation and management.
4. Integrate persistent message storage with AI response generation.
5. Retrieve previous messages to provide conversational context.
6. Implement streaming AI responses.
7. Add security and integration tests, including user data isolation.

## Project Status

NexoraAI is under active development.

The initial AI integration and database foundation have been implemented. The next phase focuses on authentication, secure conversation management, persistent chat history, and real-time AI interactions.