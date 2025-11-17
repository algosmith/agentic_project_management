# Testing Guide - Agentic Primavera EPPM

This guide shows you how to test individual agents and components before the full system is implemented.

---

## 🚀 Quick Start - Test a Single Agent

### Prerequisites

You only need Python 3.11+ installed. No database or API keys required for basic testing!

### Running the Test

```bash
# Navigate to backend directory
cd backend

# Run the test script (no dependencies needed for basic test)
python test_agent_simple.py
```

This will run:

1. **NLP Processor Test** - Shows how the system understands natural language
2. **Task Creation Agent Test** - Demonstrates creating tasks from conversation
3. **Interactive Demo** - Chat with the agent in real-time!

---

## 📋 What You'll See

### Test 1: NLP Processor

```
🧠 Processing message: "Create a new task called Site Preparation for 10 days"
✅ Intent: create_task
✅ Entities found: 3

📊 Result: {
    'intent': {'type': 'create_task', 'confidence': 0.85},
    'entities': {
        'task_name': 'Site',
        'duration': 10,
        'duration_type': 'days'
    }
}
```

### Test 2: Task Creation Agent

```
✨ ***** Starting task creation from NL...
📝 Parsing task description...
💾 Task created: Site Preparation
✅ ***** Task creation done.

✓ Created task "Site Preparation" with duration 10 days
```

### Interactive Demo

```
💬 You: Create a task called Testing that takes 5 days

🤖 Agent: ✓ Created task "Testing" with duration 5 days
📋 Task Details: {
    'id': 'task-001',
    'name': 'Testing',
    'duration': 5,
    'duration_type': 'days'
}
```

---

## 🧪 Testing Individual Components

### Test NLP Processor Only

Create a file `test_nlp.py`:

```python
import asyncio
from test_agent_simple import SimpleNLPProcessor, MockLLMClient

async def main():
    llm = MockLLMClient()
    nlp = SimpleNLPProcessor(llm)

    message = "Create a project called Mobile App"
    result = await nlp.process_message(message)

    print(f"Intent: {result['intent']}")
    print(f"Entities: {result['entities']}")

asyncio.run(main())
```

Run: `python test_nlp.py`

### Test Task Agent Only

Create a file `test_task.py`:

```python
import asyncio
from test_agent_simple import SimpleTaskAgent, MockDBSession, MockLLMClient

async def main():
    db = MockDBSession()
    llm = MockLLMClient()
    agent = SimpleTaskAgent(db, llm)

    result = await agent.process(
        {'message': 'Add task Review for 3 days'},
        {'project_id': 'test-project'}
    )

    print(result['message'])
    print(f"Task: {result['task']}")

asyncio.run(main())
```

Run: `python test_task.py`

---

## 🔧 Testing with Full Dependencies

Once you have dependencies installed:

### 1. Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 2. Test Database Models

```python
# test_models.py
from app.models import Project, Task, User
from datetime import date

def test_models():
    # Create a project
    project = Project(
        name='Test Project',
        code='TEST-001',
        start_date=date(2026, 1, 1)
    )
    print(f"Created: {project}")

    # Create a task
    task = Task(
        name='Test Task',
        code='TASK-001',
        duration=10.0,
        project_id='proj-123'
    )
    print(f"Created: {task}")

test_models()
```

### 3. Test Services (with Mock DB)

```python
# test_services.py
import asyncio
from unittest.mock import AsyncMock
from app.services import ProjectService
from app.schemas.project import ProjectCreate

async def test_project_service():
    # Mock database session
    mock_session = AsyncMock()

    # Initialize service
    service = ProjectService(mock_session)

    # Test (will hit TODO, but structure works)
    project_data = ProjectCreate(
        name='Test Project',
        code='TEST-001',
        owner_id='user-123'
    )

    print(f"Service initialized: {service}")
    print(f"Ready to create project: {project_data.name}")

asyncio.run(test_project_service())
```

---

## 🤖 Testing with Real LLM

To test with actual OpenAI/Anthropic:

### 1. Set up environment

```bash
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY or ANTHROPIC_API_KEY
```

### 2. Create LLM test

```python
# test_llm.py
import asyncio
from openai import AsyncOpenAI
import os

async def test_openai():
    client = AsyncOpenAI(api_key=os.getenv('OPENAI_API_KEY'))

    response = await client.chat.completions.create(
        model='gpt-4',
        messages=[
            {
                'role': 'system',
                'content': 'You are a project management assistant.'
            },
            {
                'role': 'user',
                'content': 'Extract the task name and duration from: "Create task Site Prep for 10 days"'
            }
        ]
    )

    print(response.choices[0].message.content)

asyncio.run(test_openai())
```

Run: `python test_llm.py`

---

## 🗄️ Testing with Real Database

### 1. Start Database

```bash
# From project root
docker-compose up -d postgres
```

### 2. Set up Alembic (once implemented)

```bash
cd backend
alembic upgrade head
```

### 3. Test Database Connection

```python
# test_db.py
import asyncio
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from app.models import Project

async def test_database():
    # Create engine
    engine = create_async_engine(
        'postgresql+asyncpg://postgres:postgres@localhost:5432/primavera_eppm'
    )

    # Create session
    async_session = sessionmaker(
        engine, class_=AsyncSession, expire_on_commit=False
    )

    async with async_session() as session:
        # Create a project
        project = Project(
            name='Database Test Project',
            code='DB-001'
        )
        session.add(project)
        await session.commit()

        print(f"✅ Created project: {project.name}")

asyncio.run(test_database())
```

---

## 📊 Testing Strategies

### Unit Tests (pytest)

```python
# tests/test_nlp.py
import pytest
from app.agents.nlp_processor import NLPProcessor

@pytest.mark.asyncio
async def test_intent_classification():
    nlp = NLPProcessor(mock_db, mock_llm)
    result = await nlp.classify_intent("Create a project")

    assert result['type'] == 'create_project'
    assert result['confidence'] > 0.7

@pytest.mark.asyncio
async def test_entity_extraction():
    nlp = NLPProcessor(mock_db, mock_llm)
    result = await nlp.extract_entities("Task for 10 days")

    assert 'duration' in result
    assert result['duration'] == 10
```

Run: `pytest tests/`

### Integration Tests

```python
# tests/integration/test_task_creation.py
import pytest
from app.agents import TaskCreationAgent
from app.services import TaskService

@pytest.mark.asyncio
async def test_end_to_end_task_creation(db_session, llm_client):
    # Initialize agent
    agent = TaskCreationAgent(db_session, llm_client)

    # Process message
    result = await agent.process(
        {'message': 'Create task Testing for 5 days'},
        {'project_id': 'test-proj'}
    )

    # Verify task was created
    assert result['success'] == True
    assert result['task']['duration'] == 5

    # Verify in database
    service = TaskService(db_session)
    task = await service.get_task_by_id(result['task']['id'])
    assert task is not None
```

---

## 🎯 Test Coverage Goals

- **Unit Tests:** 80%+ coverage
- **Integration Tests:** Key workflows covered
- **E2E Tests:** Main user scenarios

---

## 💡 Tips

1. **Start Simple** - Use `test_agent_simple.py` to understand flow
2. **Mock First** - Test logic before connecting real services
3. **Incremental** - Add real components one at a time
4. **Log Everything** - Use emoji logging to track flow
5. **Test Early** - Write tests as you implement methods

---

## 🐛 Troubleshooting

### "Module not found" Error

```bash
# Make sure you're in the backend directory
cd backend

# Install dependencies
pip install -r requirements.txt
```

### "Database connection failed"

```bash
# Start database
docker-compose up -d postgres

# Check it's running
docker-compose ps
```

### "Import error from app"

```bash
# Add backend to Python path
export PYTHONPATH="${PYTHONPATH}:$(pwd)"

# Or use absolute imports in tests
```

---

## 📚 Next Steps

1. ✅ Run `test_agent_simple.py` to see agents in action
2. Implement TODO methods in service classes
3. Add database persistence
4. Connect to real LLM APIs
5. Write comprehensive test suite
6. Add integration tests
7. Set up CI/CD with automated testing

---

**Happy Testing!** 🎉
