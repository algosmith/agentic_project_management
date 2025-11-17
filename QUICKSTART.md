# Quick Start - Test an Agent

Want to see the AI agents in action **right now**? No setup required!

---

## ⚡ Run in 10 Seconds

```bash
# 1. Navigate to backend
cd backend

# 2. Run the test script (Python 3.11+ required)
python test_agent_simple.py
```

**That's it!** No database, no API keys, no dependencies needed.

---

## 🎬 What You'll See

### Automatic Tests

The script will automatically run:

1. **🧠 NLP Processor Test**

   - Shows how the system understands natural language
   - Extracts intents and entities from messages
   - Example: "Create task Site Prep for 10 days" → extracts task name, duration

2. **✨ Task Creation Agent Test**
   - Demonstrates creating tasks from conversation
   - Processes natural language and creates structured tasks
   - Shows how agents work together (NLP → Task Agent)

### Interactive Demo

After the tests, you can **chat with the agent**:

```
💬 You: Create a task called Testing that takes 5 days

🤖 Agent: ✓ Created task "Testing" with duration 5 days
📋 Task Details: {
    'id': 'task-001',
    'name': 'Testing',
    'duration': 5,
    'duration_type': 'days',
    'project_id': 'demo-project'
}
```

Try commands like:

- `Create a task called Code Review for 3 days`
- `Add task Documentation that takes 2 days`
- `Create task Deployment for 1 day`

Type `quit` to exit.

---

## 📊 Example Output

```
============================================================
🚀 AGENTIC PRIMAVERA EPPM - AGENT TEST SUITE
============================================================

============================================================
🧪 TEST 1: NLP Processor
============================================================

--- Test Message 1 ---
🧠 Processing message: "Create a new task called Site Preparation for 10 days"
✅ Intent: create_task
✅ Entities found: 3
📊 Result: {
    'intent': {'type': 'create_task', 'confidence': 0.85},
    'entities': {
        'task_name': 'Site',
        'duration': 10,
        'duration_type': 'days'
    },
    'confidence': 0.85,
    'original_message': 'Create a new task called Site Preparation for 10 days'
}

✅ NLP Processor test complete!

============================================================
🧪 TEST 2: Task Creation Agent
============================================================

✅ NLP Processor initialized
✅ Task Creation Agent initialized

🎯 Agent Capabilities:
   - Create tasks from natural language
   - Extract task attributes
   - Set up dependencies

--- Test Case 1 ---
✨ ***** Starting task creation from NL...
🧠 Processing message: "Create a task called Site Preparation that takes 10 days"
🎯 Classifying intent...
✅ Intent: create_task
✅ Entities found: 3
📝 Parsing task description...
🔍 Extracting entities...
💾 Task created: Site Preparation
✅ ***** Task creation done.

✓ Created task "Site Preparation" with duration 10 days
📋 Task Details: {
    'id': 'task-001',
    'name': 'Site Preparation',
    'duration': 10,
    'duration_type': 'days',
    'description': 'Create a task called Site Preparation that takes 10 days',
    'project_id': 'project-123'
}

✅ Task Agent test complete!
```

---

## 🎯 What This Demonstrates

### 1. **Natural Language Processing**

- Intent classification (what does the user want?)
- Entity extraction (what are the details?)
- Confidence scoring

### 2. **Agent Architecture**

- How agents are initialized
- How they process requests
- How they work together

### 3. **Data Flow**

```
User Message
    ↓
NLP Processor (understand intent)
    ↓
Task Agent (create task)
    ↓
Result (structured data)
```

### 4. **Agent Capabilities**

- Each agent has specific capabilities
- Agents can be composed for complex workflows
- Modular design allows easy extension

---

## 🔄 How It Works (Behind the Scenes)

```python
# 1. User sends message
message = "Create task Testing for 5 days"

# 2. NLP Processor analyzes
intent = nlp.classify_intent(message)  # → "create_task"
entities = nlp.extract_entities(message)  # → {name: "Testing", duration: 5}

# 3. Task Agent creates task
task = agent.create_task(entities)

# 4. Return structured result
result = {
    'success': True,
    'task': task,
    'message': '✓ Created task "Testing"'
}
```

---

## 💡 Key Concepts Demonstrated

### Agentic Architecture

- **Specialized Agents**: Each agent handles specific domain
- **Orchestration**: Agents work together through orchestrator
- **Context Awareness**: Agents maintain conversation context

### Natural Language Understanding

- **Intent Classification**: What action to perform?
- **Entity Extraction**: What are the parameters?
- **Confidence Scoring**: How certain is the understanding?

### Modular Design

- **Base Agent**: Common functionality for all agents
- **Service Layer**: Business logic separated from agents
- **Mock Components**: Can test without full infrastructure

---

## 📚 Next Steps

### 1. **Explore the Code**

Look at `test_agent_simple.py` to see:

- How agents are structured
- How NLP processing works
- How to build your own agents

### 2. **Read the Guides**

- `TESTING_GUIDE.md` - Comprehensive testing instructions
- `backend/README.md` - Backend development guide
- `ARCHITECTURE.md` - System architecture details

### 3. **Implement More**

The test uses simplified versions. Implement:

- Real LLM integration (OpenAI/Anthropic)
- Database persistence
- More complex agent workflows
- Additional agent capabilities

### 4. **Run Full System**

Once implemented:

```bash
# Start infrastructure
docker-compose up -d

# Run backend
cd backend
python -m app.main

# Run frontend
cd frontend
npm run dev
```

---

## 🤔 Understanding the Mock

The test script uses **mock components** so you can test without:

- ❌ Database setup
- ❌ API keys
- ❌ External dependencies

### Mock Components

- `MockLLMClient` - Simulates LLM responses
- `MockDBSession` - Simulates database operations
- `SimpleNLPProcessor` - Pattern matching instead of real NLP
- `SimpleTaskAgent` - In-memory task creation

### Real Implementation (Coming)

- `OpenAI/Anthropic Client` - Real LLM
- `AsyncSession` - Real database
- `spaCy/LangChain` - Advanced NLP
- `TaskService` - Database persistence

---

## 🎓 Learning Path

1. ✅ **Run the test** - See agents in action
2. 📖 **Read the code** - Understand structure
3. 🔧 **Modify it** - Try adding features
4. 🏗️ **Build real version** - Implement TODOs
5. 🚀 **Deploy** - Production-ready system

---

## 💻 System Requirements

**Minimum:**

- Python 3.11+
- 50MB free space

**For Full Development:**

- Python 3.11+
- Docker & Docker Compose
- 2GB RAM
- OpenAI/Anthropic API key

---

## 🆘 Troubleshooting

### "python: command not found"

```bash
# Try python3
python3 test_agent_simple.py
```

### "No module named 'asyncio'"

```bash
# You need Python 3.11+
python --version

# Upgrade Python if needed
```

### Want to modify the test?

Edit `test_agent_simple.py` and:

- Change test messages
- Add new test cases
- Modify agent behavior
- Experiment with different scenarios

---

## 🎉 Success!

If you saw the tests run and could chat with the agent, **you've successfully run your first AI agent!**

Now you understand:

- ✅ How agents process natural language
- ✅ How agents create structured data
- ✅ How the system architecture works
- ✅ Where to implement real functionality

**Ready to build the full system? Check out `PROJECT_PLAN.md` for next steps!**

---

Questions? See:

- `TESTING_GUIDE.md` - Detailed testing
- `backend/README.md` - Backend development
- `README.md` - Full project overview
