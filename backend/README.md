# Backend - Agentic Primavera EPPM

Python/FastAPI backend for the Agentic Primavera EPPM system.

---

## 🚀 Quick Start - Test an Agent

**No setup required!** Test agents without database or API keys:

```bash
python test_agent_simple.py
```

This runs:

- ✅ NLP Processor test (intent classification, entity extraction)
- ✅ Task Creation Agent test (creating tasks from natural language)
- ✅ Interactive demo (chat with the agent!)

**See [../TESTING_GUIDE.md](../TESTING_GUIDE.md) for detailed testing instructions.**

---

## 📁 Project Structure

```
backend/
├── app/
│   ├── agents/           # AI agents for automation
│   │   ├── base_agent.py
│   │   ├── nlp_processor.py
│   │   ├── task_agent.py
│   │   ├── scheduling_agent.py
│   │   ├── resource_agent.py
│   │   ├── risk_agent.py
│   │   ├── reporting_agent.py
│   │   └── orchestrator.py
│   ├── api/              # API endpoints (to be implemented)
│   ├── core/             # Core configuration
│   │   └── config.py
│   ├── models/           # SQLAlchemy models
│   │   ├── base.py
│   │   ├── project.py
│   │   ├── task.py
│   │   ├── resource.py
│   │   ├── calendar.py
│   │   ├── conversation.py
│   │   └── user.py
│   ├── schemas/          # Pydantic schemas
│   │   ├── base.py
│   │   ├── project.py
│   │   ├── task.py
│   │   ├── resource.py
│   │   └── conversation.py
│   ├── services/         # Business logic
│   │   ├── project_service.py
│   │   ├── task_service.py
│   │   ├── resource_service.py
│   │   └── scheduling_service.py
│   ├── utils/            # Utilities
│   └── main.py           # FastAPI application
├── tests/                # Test suite
├── test_agent_simple.py  # Simple agent demo (no dependencies)
├── requirements.txt      # Python dependencies
├── .env.example          # Environment variables template
└── README.md             # This file
```

---

## 🛠️ Full Setup (For Development)

### 1. Install Dependencies

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
# Copy example environment file
cp .env.example .env

# Edit .env and add:
# - Database URL
# - OpenAI/Anthropic API keys
# - Other configuration
```

### 3. Start Database

```bash
# From project root
docker-compose up -d postgres redis
```

### 4. Run Migrations (Once Implemented)

```bash
alembic upgrade head
```

### 5. Start Server

```bash
# Development mode with auto-reload
python -m app.main

# Or using uvicorn directly
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Access:

- API: http://localhost:8000
- Docs: http://localhost:8000/api/docs
- Health: http://localhost:8000/health

---

## 🧪 Testing

### Quick Test (No Setup)

```bash
python test_agent_simple.py
```

### Unit Tests (pytest)

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app --cov-report=html

# Run specific test file
pytest tests/test_nlp.py

# Run specific test
pytest tests/test_nlp.py::test_intent_classification
```

### Type Checking

```bash
mypy app/
```

### Linting

```bash
# Check code style
flake8 app/

# Format code
black app/

# Sort imports
isort app/
```

---

## 🏗️ Development Status

### ✅ Completed

- Project structure and organization
- All database models with relationships
- Pydantic schemas for validation
- Service layer with method signatures (42 methods)
- AI agent framework (8 agents, 62 methods)
- Configuration management
- Simple test script

### 🔄 In Progress

- API endpoint implementation
- Service method implementation
- Database migrations
- LLM integration
- Authentication system

### 📋 To Do

- Implement all service methods
- Create API routers
- Set up Alembic migrations
- Connect to OpenAI/Anthropic
- Write comprehensive tests
- Add WebSocket support
- Implement background tasks

---

## 📚 Key Components

### Models (`app/models/`)

Database models using SQLAlchemy:

- **Project** - Project entity with hierarchy
- **Task** - Tasks with scheduling fields
- **Resource** - Labor, equipment, materials
- **Calendar** - Working hours and holidays
- **User** - Authentication
- **Conversation** - Chat history

### Services (`app/services/`)

Business logic layer:

- **ProjectService** - CRUD, statistics, baseline
- **TaskService** - Tasks, dependencies, critical path
- **ResourceService** - Allocation, utilization, conflicts
- **SchedulingService** - CPM algorithm, schedule calculation

### Agents (`app/agents/`)

AI automation:

- **NLPProcessor** - Natural language understanding
- **TaskCreationAgent** - Create tasks from NL
- **SchedulingAgent** - Schedule optimization
- **ResourceAgent** - Resource management
- **RiskAgent** - Risk identification
- **ReportingAgent** - Custom reports
- **AgentOrchestrator** - Multi-agent coordination

---

## 🔧 Configuration

Configuration is managed via environment variables (see `.env.example`):

```env
# Application
APP_NAME=Agentic Primavera EPPM
DEBUG=True

# Database
DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/primavera_eppm

# AI/LLM
OPENAI_API_KEY=your-key-here
LLM_MODEL=gpt-4

# Security
SECRET_KEY=your-secret-key
```

---

## 🐛 Troubleshooting

### Import Errors

```bash
# Add backend to Python path
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
```

### Database Connection Issues

```bash
# Check database is running
docker-compose ps

# Restart database
docker-compose restart postgres

# View logs
docker-compose logs postgres
```

### Port Already in Use

```bash
# Find process using port 8000
lsof -ti:8000

# Kill process
kill -9 $(lsof -ti:8000)
```

---

## 💡 Development Tips

1. **Start with test_agent_simple.py** - Understand agent flow
2. **Use type hints** - Already in place, use them!
3. **Follow logging pattern** - Start messages with emojis (🚀, ✅, 📊, etc.)
4. **Write tests first** - TDD when implementing methods
5. **Keep methods focused** - Each method does one thing well

---

## 📖 API Documentation

Once the server is running, visit:

- Swagger UI: http://localhost:8000/api/docs
- ReDoc: http://localhost:8000/api/redoc

---

## 🔐 Authentication

JWT-based authentication (to be implemented):

```python
from app.core.auth import create_access_token

token = create_access_token(data={'sub': user.id})
```

---

## 📝 Code Style

- **Format:** Use `black` with default settings
- **Imports:** Use `isort` with black-compatible profile
- **Type hints:** Required for all functions
- **Docstrings:** Google style, comprehensive
- **Logging:** Use emoji prefixes for readability

Example:

```python
async def create_project(
    self,
    project_data: ProjectCreate,
    user_id: str
) -> Project:
    '''
    🚀 Create a new project.

    Args:
        project_data: Project creation data
        user_id: ID of the user creating the project

    Returns:
        Created project instance

    Raises:
        ValueError: If validation fails
    '''
    logger.info('🚀 ***** Starting project creation...')
    # Implementation here
    logger.info('✅ ***** Project creation done.')
```

---

## 🤝 Contributing

1. Follow the coding style
2. Write tests for new features
3. Update documentation
4. Keep methods small and focused
5. Use type hints everywhere

---

## 📚 Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy Docs](https://docs.sqlalchemy.org/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [LangChain Docs](https://python.langchain.com/)
- [OpenAI API Reference](https://platform.openai.com/docs/)

---

**For detailed testing instructions, see [../TESTING_GUIDE.md](../TESTING_GUIDE.md)**
