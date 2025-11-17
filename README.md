# Agentic Primavera EPPM

> An AI-powered, conversational project management platform inspired by Oracle Primavera EPPM

## 🎯 Vision

Transform complex project management into simple conversations. Manage enterprise-level projects, schedules, resources, and risks through natural language interactions powered by AI agents.

## ✨ Key Features

### 🤖 Fully Agentic

- **Natural Language Interface** - Manage everything through conversation
- **Intelligent Agents** - AI agents for scheduling, resources, risks, and reporting
- **Autonomous Automation** - System handles complex calculations and optimizations
- **Proactive Insights** - Get suggestions and alerts before problems occur

### 📊 Enterprise Project Management

- **Multi-Project Support** - Manage portfolios of complex projects
- **CPM Scheduling** - Critical Path Method with dependency management
- **Resource Planning** - People, equipment, and material allocation
- **What-If Analysis** - Scenario planning and baseline comparison
- **Gantt Charts** - Visual timeline and dependency representation

### 🎨 Simple & Beautiful UI

- **Clean Design** - Focus on conversation and visualization
- **Real-time Updates** - WebSocket-powered live collaboration
- **Responsive** - Works on desktop, tablet, and mobile
- **Accessible** - WCAG 2.1 compliant

## 🏗️ Technology Stack

### Frontend

- React 18 + TypeScript
- Tailwind CSS + Shadcn/ui
- Zustand for state management
- React Flow for Gantt charts
- Vite for blazing-fast builds

### Backend

- Python 3.11+ with FastAPI
- PostgreSQL for data persistence
- Redis for caching and sessions
- SQLAlchemy 2.0 ORM
- Pydantic v2 for validation

### AI/ML

- OpenAI GPT-4 / Anthropic Claude
- LangChain for agent orchestration
- spaCy for NLP
- Vector DB for semantic search

## 🚀 Quick Start

### Prerequisites

```bash
- Python 3.11+
- Node.js 18+
- PostgreSQL 15+
- Redis
- Docker & Docker Compose (optional)
```

### Installation

#### Using Docker Compose (Recommended)

```bash
# Clone the repository
git clone <repository-url>
cd agentic_primavera_eppm

# Set up environment variables
cp .env.example .env
# Edit .env with your API keys

# Start all services
docker-compose up -d

# Frontend: http://localhost:3000
# Backend: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

#### Manual Setup

**Backend:**

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up database
alembic upgrade head

# Run development server
uvicorn app.main:app --reload
```

**Frontend:**

```bash
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

## 📖 Usage Examples

### Create a Project

```
You: "Create a new software development project called 'Mobile App v2.0'
      starting March 1, 2026 with a budget of $500,000"

AI: ✓ Created project 'Mobile App v2.0' (P-001)
    - Start: March 1, 2026
    - Budget: $500,000
    - Status: Planning

    What would you like to add?
```

### Add Tasks with Dependencies

```
You: "Add these tasks: Requirements gathering (5 days), UI design (10 days
      after requirements), Development (30 days after design), and Testing
      (10 days after development)"

AI: ✓ Created 4 tasks with dependencies:
    1. Requirements Gathering (5d) - Mar 1-6
    2. UI Design (10d) - Mar 9-20 [Follows: Requirements]
    3. Development (30d) - Mar 23-Apr 30 [Follows: UI Design]
    4. Testing (10d) - May 1-14 [Follows: Development]

    📊 Project Duration: 55 days
    🎯 Critical Path: All tasks are critical
    📅 Expected Completion: May 14, 2026
```

### Resource Management

```
You: "Assign Sarah Chen (senior developer) to Development task.
      She works 6 hours per day."

AI: ✓ Assigned Sarah Chen to Development
    - Allocation: 6h/day (75%)
    - Cost: $18,000 (based on $100/hr rate)

    ℹ️ Sarah's total allocation across all projects: 85%
    Still available for 15% more work.
```

### Get Insights

```
You: "What are the biggest risks to this project?"

AI: 🚨 Risk Analysis for Mobile App v2.0:

    HIGH RISKS:
    1. ⚠️ Zero float on critical path
       Impact: Any delay directly impacts deadline
       Mitigation: Consider adding buffer time or fast-tracking

    2. ⚠️ Single resource on Development (Sarah Chen)
       Impact: Resource unavailability would stall project
       Mitigation: Add backup developer or cross-train team

    MEDIUM RISKS:
    3. 📊 No testing overlap with development
       Impact: Late defect discovery
       Suggestion: Start testing phase 5 days earlier (overlap)

    Would you like me to create a risk mitigation plan?
```

## 📁 Project Structure

```
agentic_primavera_eppm/
├── backend/
│   ├── app/
│   │   ├── agents/          # AI agents
│   │   ├── api/             # API endpoints
│   │   ├── core/            # Configuration
│   │   ├── models/          # Database models
│   │   ├── schemas/         # Pydantic schemas
│   │   ├── services/        # Business logic
│   │   └── main.py          # FastAPI app
│   ├── alembic/             # Database migrations
│   ├── tests/               # Backend tests
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/      # React components
│   │   ├── pages/           # Page components
│   │   ├── store/           # State management
│   │   ├── services/        # API clients
│   │   ├── utils/           # Utilities
│   │   └── App.tsx
│   ├── public/
│   └── package.json
├── docker-compose.yml
├── ARCHITECTURE.md
├── PROJECT_PLAN.md
└── # Agentic Primavera EPPM

**AI-Powered Project Management Platform with Natural Language Interface**

An intelligent, agentic project management system inspired by Oracle Primavera EPPM that enables users to manage complex projects entirely through natural language conversations. The system uses specialized AI agents to autonomously handle scheduling, resource allocation, risk analysis, and reporting.

---

## 🎯 Vision

Create an enterprise-grade project management platform where users can:
- Create and manage projects through natural conversation
- Automatically optimize schedules using AI
- Get intelligent suggestions for resource allocation
- Identify risks and receive mitigation strategies
- Generate custom reports on demand
- Visualize project data in interactive dashboards

---

## 🏗️ Architecture

### Backend (Python/FastAPI)
- **FastAPI** for high-performance REST API
- **PostgreSQL** for reliable data storage
- **Redis** for caching and session management
- **SQLAlchemy** for ORM with async support
- **Pydantic** for data validation

### AI/ML
- **OpenAI GPT-4** / **Anthropic Claude** for natural language understanding
- **LangChain** for agent orchestration
- **spaCy** for entity extraction
- Specialized AI agents:
  - Task Creation Agent
  - Scheduling Agent
  - Resource Agent
  - Risk Agent
  - Reporting Agent

### Frontend (React/TypeScript)
- **React 18** with TypeScript
- **Vite** for fast development
- **Zustand** for state management
- **Tailwind CSS** for styling
- Real-time updates via WebSocket

---

## 📁 Project Structure

```

agentic_primavera_eppm/
├── backend/
│ ├── app/
│ │ ├── agents/ # AI agents for automation
│ │ │ ├── base_agent.py
│ │ │ ├── nlp_processor.py
│ │ │ ├── task_agent.py
│ │ │ ├── scheduling_agent.py
│ │ │ ├── resource_agent.py
│ │ │ ├── risk_agent.py
│ │ │ ├── reporting_agent.py
│ │ │ └── orchestrator.py
│ │ ├── api/ # API endpoints
│ │ ├── core/ # Core configuration
│ │ │ └── config.py
│ │ ├── models/ # Database models
│ │ │ ├── project.py
│ │ │ ├── task.py
│ │ │ ├── resource.py
│ │ │ ├── calendar.py
│ │ │ ├── conversation.py
│ │ │ └── user.py
│ │ ├── schemas/ # Pydantic schemas
│ │ ├── services/ # Business logic
│ │ │ ├── project_service.py
│ │ │ ├── task_service.py
│ │ │ ├── resource_service.py
│ │ │ └── scheduling_service.py
│ │ ├── utils/ # Utilities
│ │ └── main.py # Application entry point
│ ├── tests/ # Backend tests
│ ├── requirements.txt # Python dependencies
│ └── .env.example # Environment variables template
│
├── frontend/
│ ├── src/
│ │ ├── components/ # React components
│ │ │ ├── Chat/
│ │ │ │ └── ChatInterface.tsx
│ │ │ ├── Gantt/
│ │ │ │ └── GanttChart.tsx
│ │ │ └── Dashboard/
│ │ │ └── ProjectDashboard.tsx
│ │ ├── services/ # API services
│ │ │ └── api.ts
│ │ ├── store/ # State management
│ │ │ └── projectStore.ts
│ │ ├── hooks/ # Custom React hooks
│ │ ├── types/ # TypeScript types
│ │ └── utils/ # Utilities
│ ├── package.json # Node dependencies
│ ├── vite.config.ts # Vite configuration
│ └── tsconfig.json # TypeScript configuration
│
├── docs/ # Documentation
├── scripts/ # Utility scripts
├── docker-compose.yml # Docker services
├── .gitignore # Git ignore rules
├── ARCHITECTURE.md # Technical architecture
├── PROJECT_PLAN.md # Development plan
└── README.md # This file

````

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.11+**
- **Node.js 18+**
- **Docker & Docker Compose** (recommended)
- **PostgreSQL 15+** (if not using Docker)
- **Redis** (if not using Docker)

### Quick Start with Docker

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd agentic_primavera_eppm
````

2. **Set up environment variables**

   ```bash
   cp backend/.env.example backend/.env
   # Edit backend/.env and add your API keys
   ```

3. **Start services**

   ```bash
   docker-compose up -d
   ```

4. **Access the application**
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:8000
   - API Docs: http://localhost:8000/api/docs
   - Database Admin: http://localhost:8080

### Manual Setup

#### Backend Setup

1. **Create virtual environment**

   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment**

   ```bash
   cp .env.example .env
   # Edit .env with your database URL and API keys
   ```

4. **Run migrations** (once implemented)

   ```bash
   alembic upgrade head
   ```

5. **Start the server**
   ```bash
   python -m app.main
   # Or: uvicorn app.main:app --reload
   ```

#### Frontend Setup

1. **Install dependencies**

   ```bash
   cd frontend
   npm install
   ```

2. **Start development server**
   ```bash
   npm run dev
   ```

---

## 🧪 Development

### Backend Development

- **Format code**: `black app/`
- **Lint**: `flake8 app/`
- **Type check**: `mypy app/`
- **Run tests**: `pytest`

### Frontend Development

- **Format code**: `npm run format`
- **Lint**: `npm run lint`
- **Type check**: `npm run type-check`
- **Build**: `npm run build`

---

## 📚 Documentation

- **[ARCHITECTURE.md](./ARCHITECTURE.md)** - Detailed system architecture
- **[PROJECT_PLAN.md](./PROJECT_PLAN.md)** - Development roadmap and progress
- **API Documentation** - Available at `/api/docs` when running

---

## 🎯 Key Features

### ✅ Implemented (Phase 1 - In Progress)

- Complete data models for projects, tasks, resources, calendars
- Service layer architecture with method signatures
- AI agent framework with specialized agents
- Frontend component structure
- Development environment setup

### 🔄 In Development

- API endpoints implementation
- Service method implementation
- Database migrations
- LLM integration
- Frontend-backend connection
- Authentication system

### 📋 Planned

- CPM scheduling algorithm
- Gantt chart visualization
- Resource management
- Risk analysis
- Custom reporting
- Real-time collaboration
- Mobile app

---

## 🤖 AI Agents

The system includes specialized AI agents:

1. **NLP Processor** - Understands natural language input
2. **Task Creation Agent** - Creates tasks from conversations
3. **Scheduling Agent** - Optimizes project schedules
4. **Resource Agent** - Manages resource allocation
5. **Risk Agent** - Identifies and mitigates risks
6. **Reporting Agent** - Generates custom reports
7. **Agent Orchestrator** - Coordinates multi-agent workflows

---

## 🛠️ Technology Stack

### Backend

- FastAPI, SQLAlchemy, Pydantic
- PostgreSQL, Redis
- OpenAI/Anthropic APIs, LangChain
- spaCy for NLP

### Frontend

- React 18, TypeScript
- Vite, Tailwind CSS
- Zustand, Axios
- Socket.io for WebSocket

### DevOps

- Docker & Docker Compose
- GitHub Actions (planned)
- Kubernetes (production)

---

## 📝 Example Usage

```
User: "Create a new construction project called 'Downtown Office Building'
       with a start date of January 1, 2026, and a budget of $5 million."

System: "✓ Created project 'Downtown Office Building' (ID: P-001)
         - Start Date: Jan 1, 2026
         - Budget: $5,000,000
         - Status: Planning

         What would you like to add next?"

User: "Add these tasks: Site preparation (10 days), Foundation work (20 days
       after site prep), and Steel structure (30 days after foundation)."

System: "✓ Created 3 tasks with dependencies:
         1. Site Preparation (10d) - Start: Jan 1, 2026
         2. Foundation Work (20d) - Start: Jan 15, 2026 (FS: Site Preparation)
         3. Steel Structure (30d) - Start: Feb 10, 2026 (FS: Foundation Work)

         Critical path updated. Project end date: Mar 20, 2026"
```

---

## 🤝 Contributing

This is currently a development project. Contribution guidelines will be added as the project matures.

---

## 📄 License

[License information to be added]

---

## 📞 Contact

[Contact information to be added]

---

## 🙏 Acknowledgments

Inspired by Oracle Primavera EPPM and modern AI agent frameworks.

````

## 🔧 Configuration

### Environment Variables

**Backend (.env):**
```env
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/primavera_db

# Redis
REDIS_URL=redis://localhost:6379

# AI Services
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...

# Security
SECRET_KEY=your-secret-key-here
ALLOWED_ORIGINS=http://localhost:3000

# Application
DEBUG=True
LOG_LEVEL=INFO
````

**Frontend (.env):**

```env
VITE_API_BASE_URL=http://localhost:8000
VITE_WS_URL=ws://localhost:8000/ws
```

## 🧪 Testing

### Backend Tests

```bash
cd backend
pytest tests/ -v --cov=app
```

### Frontend Tests

```bash
cd frontend
npm run test
npm run test:coverage
```

### End-to-End Tests

```bash
npm run test:e2e
```

## 📚 Documentation

- **[Project Plan](PROJECT_PLAN.md)** - Detailed implementation roadmap
- **[Architecture](ARCHITECTURE.md)** - System design and technical architecture
- **[API Documentation](http://localhost:8000/docs)** - Interactive API docs (when running)
- **[User Guide](#)** - Coming soon
- **[Developer Guide](#)** - Coming soon

## 🛣️ Roadmap

### Phase 1: Foundation ✅ (Planned)

- Basic project and task management
- REST API and database setup
- Simple chat interface

### Phase 2: AI Integration 🚧 (Planned)

- Natural language processing
- Task creation agent
- Conversation context

### Phase 3: Scheduling Engine (Planned)

- CPM algorithm implementation
- Dependency management
- Gantt chart visualization

### Phase 4: Resource Management (Planned)

- Resource allocation
- Utilization tracking
- Conflict detection

### Phase 5: Advanced Agents (Planned)

- Scheduling optimization agent
- Resource allocation agent
- Risk analysis agent
- Reporting agent

### Phase 6: Analytics & Reporting (Planned)

- Custom reports
- Dashboards and KPIs
- Data visualization

### Phase 7: Production Ready (Planned)

- Security hardening
- Performance optimization
- Multi-tenancy
- Deployment

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

### Development Workflow

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Inspired by Oracle Primavera P6 and EPPM
- Built with amazing open-source technologies
- Powered by cutting-edge AI models

## 📞 Support

- **Documentation:** [docs.example.com](#)
- **Issues:** [GitHub Issues](https://github.com/yourusername/agentic_primavera_eppm/issues)
- **Discussions:** [GitHub Discussions](https://github.com/yourusername/agentic_primavera_eppm/discussions)
- **Email:** support@example.com

## 🌟 Star History

If you find this project useful, please consider giving it a star! ⭐

---

**Built with ❤️ by the Agentic PM Team**

_Last Updated: 2025-10-16_
