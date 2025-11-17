# Agentic Primavera EPPM - System Architecture

## Overview

This document describes the technical architecture for the Agentic Primavera EPPM system - an AI-powered project management platform with natural language interface.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         CLIENT TIER                              │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │              React Frontend Application                     │ │
│  │  ┌──────────────┐  ┌──────────────┐  ┌─────────────────┐  │ │
│  │  │ Chat Interface│  │ Gantt Chart  │  │   Dashboards    │  │ │
│  │  │   Component   │  │  Component   │  │   & Reports     │  │ │
│  │  └──────────────┘  └──────────────┘  └─────────────────┘  │ │
│  │  ┌──────────────────────────────────────────────────────┐  │ │
│  │  │          State Management (Redux/Zustand)            │  │ │
│  │  └──────────────────────────────────────────────────────┘  │ │
│  └────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
                              ▲ │
                              │ │ HTTP/WebSocket
                              │ ▼
┌─────────────────────────────────────────────────────────────────┐
│                        API GATEWAY                               │
│                 (FastAPI / API Router)                           │
│     Authentication, Rate Limiting, Request Routing               │
└─────────────────────────────────────────────────────────────────┘
                              ▲ │
                              │ │
        ┌─────────────────────┴─┴──────────────────────┐
        │                                               │
        ▼                                               ▼
┌──────────────────────┐                  ┌──────────────────────┐
│   REST API Service   │                  │  WebSocket Service   │
│    (FastAPI)         │                  │  (Real-time updates) │
└──────────────────────┘                  └──────────────────────┘
        │                                               │
        │                                               │
        ▼                                               ▼
┌─────────────────────────────────────────────────────────────────┐
│                      APPLICATION TIER                            │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │                  Core Services Layer                        │ │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────────┐  │ │
│  │  │ Project  │ │   Task   │ │ Resource │ │  Scheduling  │  │ │
│  │  │ Service  │ │ Service  │ │ Service  │ │   Service    │  │ │
│  │  └──────────┘ └──────────┘ └──────────┘ └──────────────┘  │ │
│  └────────────────────────────────────────────────────────────┘ │
│                                                                   │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │                   AI Agent Layer                            │ │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────────┐  │ │
│  │  │   NLP    │ │Task Agent│ │ Schedule │ │   Resource   │  │ │
│  │  │ Processor│ │  (Create)│ │  Agent   │ │    Agent     │  │ │
│  │  └──────────┘ └──────────┘ └──────────┘ └──────────────┘  │ │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────────────────────┐  │ │
│  │  │   Risk   │ │ Reporting│ │   Agent Orchestrator     │  │ │
│  │  │  Agent   │ │  Agent   │ │   (Coordination)         │  │ │
│  │  └──────────┘ └──────────┘ └──────────────────────────┘  │ │
│  └────────────────────────────────────────────────────────────┘ │
│                                                                   │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │                  Business Logic Layer                       │ │
│  │   Domain Models, Validators, Business Rules, Utilities      │ │
│  └────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                         DATA TIER                                │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────┐  │
│  │   PostgreSQL     │  │   Redis Cache    │  │   Vector DB  │  │
│  │  (Primary DB)    │  │  (Session/Cache) │  │  (Embeddings)│  │
│  └──────────────────┘  └──────────────────┘  └──────────────┘  │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│                    EXTERNAL SERVICES                             │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────┐  │
│  │   LLM API        │  │   File Storage   │  │   Email/     │  │
│  │(OpenAI/Anthropic)│  │   (S3/Azure)     │  │   Notify     │  │
│  └──────────────────┘  └──────────────────┘  └──────────────┘  │
└─────────────────────────────────────────────────────────────────┘
```

## Technology Stack

### Frontend
- **Framework:** React 18+
- **Language:** TypeScript
- **State Management:** Zustand or Redux Toolkit
- **UI Components:** 
  - Tailwind CSS for styling
  - Shadcn/ui or Material-UI for component library
  - React Flow or D3.js for Gantt charts
- **HTTP Client:** Axios
- **WebSocket:** Socket.io-client
- **Build Tool:** Vite
- **Testing:** Jest, React Testing Library

### Backend
- **Framework:** FastAPI (Python 3.11+)
- **Language:** Python
- **API Documentation:** OpenAPI/Swagger (auto-generated)
- **Async Runtime:** asyncio, uvicorn
- **WebSocket:** python-socketio
- **ORM:** SQLAlchemy 2.0+
- **Validation:** Pydantic v2
- **Testing:** pytest, pytest-asyncio

### AI/ML
- **LLM Integration:** 
  - OpenAI API (GPT-4)
  - Anthropic Claude (alternative)
  - LangChain for agent orchestration
- **NLP:** spaCy, NLTK
- **Vector Database:** Pinecone or Qdrant (for semantic search)
- **Embeddings:** OpenAI embeddings

### Database & Storage
- **Primary Database:** PostgreSQL 15+
- **Caching:** Redis
- **File Storage:** AWS S3 / Azure Blob Storage
- **Migration:** Alembic

### Infrastructure
- **Containerization:** Docker, Docker Compose
- **Orchestration:** Kubernetes (production)
- **CI/CD:** GitHub Actions
- **Monitoring:** Prometheus, Grafana
- **Logging:** ELK Stack (Elasticsearch, Logstash, Kibana)
- **Cloud:** AWS / Azure / GCP

## Data Model

### Core Entities

```python
# Project
{
    "id": "uuid",
    "name": "string",
    "code": "string",
    "description": "text",
    "start_date": "date",
    "finish_date": "date",
    "budget": "decimal",
    "status": "enum(planning, active, on_hold, completed)",
    "owner_id": "uuid",
    "created_at": "timestamp",
    "updated_at": "timestamp"
}

# Task/Activity
{
    "id": "uuid",
    "project_id": "uuid",
    "name": "string",
    "code": "string",
    "description": "text",
    "duration": "float",
    "duration_type": "enum(hours, days)",
    "start_date": "date",
    "finish_date": "date",
    "early_start": "date",
    "early_finish": "date",
    "late_start": "date",
    "late_finish": "date",
    "total_float": "float",
    "is_critical": "boolean",
    "percent_complete": "float",
    "constraint_type": "enum(ASAP, ALAP, MSO, MFO, SNET, SNLT, FNET, FNLT)",
    "constraint_date": "date",
    "calendar_id": "uuid",
    "parent_task_id": "uuid"
}

# Task Dependency
{
    "id": "uuid",
    "predecessor_id": "uuid",
    "successor_id": "uuid",
    "type": "enum(FS, FF, SS, SF)",
    "lag": "float"
}

# Resource
{
    "id": "uuid",
    "name": "string",
    "type": "enum(labor, material, equipment)",
    "cost_per_unit": "decimal",
    "max_units": "float",
    "calendar_id": "uuid"
}

# Resource Assignment
{
    "id": "uuid",
    "task_id": "uuid",
    "resource_id": "uuid",
    "units": "float",
    "budgeted_cost": "decimal",
    "actual_cost": "decimal"
}

# Calendar
{
    "id": "uuid",
    "name": "string",
    "working_hours": "json",  # {day: [start, end]}
    "holidays": "json[]"
}

# Conversation
{
    "id": "uuid",
    "user_id": "uuid",
    "project_id": "uuid",
    "messages": "json[]",
    "context": "json",
    "created_at": "timestamp"
}
```

## API Design

### REST Endpoints

```
# Projects
GET    /api/v1/projects              - List projects
POST   /api/v1/projects              - Create project
GET    /api/v1/projects/{id}         - Get project
PUT    /api/v1/projects/{id}         - Update project
DELETE /api/v1/projects/{id}         - Delete project

# Tasks
GET    /api/v1/projects/{id}/tasks   - List tasks
POST   /api/v1/projects/{id}/tasks   - Create task
GET    /api/v1/tasks/{id}            - Get task
PUT    /api/v1/tasks/{id}            - Update task
DELETE /api/v1/tasks/{id}            - Delete task

# Dependencies
POST   /api/v1/tasks/{id}/dependencies  - Add dependency
DELETE /api/v1/dependencies/{id}         - Remove dependency

# Resources
GET    /api/v1/resources             - List resources
POST   /api/v1/resources             - Create resource
GET    /api/v1/resources/{id}        - Get resource
PUT    /api/v1/resources/{id}        - Update resource

# Assignments
POST   /api/v1/tasks/{id}/assign     - Assign resource
DELETE /api/v1/assignments/{id}      - Remove assignment

# Scheduling
POST   /api/v1/projects/{id}/schedule  - Calculate schedule
GET    /api/v1/projects/{id}/critical-path - Get critical path

# AI Chat
POST   /api/v1/chat                  - Send chat message
GET    /api/v1/conversations/{id}    - Get conversation history

# Reports
GET    /api/v1/projects/{id}/reports/{type} - Generate report
```

### WebSocket Events

```
# Client -> Server
- chat:message          - Send chat message
- project:subscribe     - Subscribe to project updates

# Server -> Client
- chat:response         - AI response
- project:updated       - Project data changed
- task:updated          - Task data changed
- schedule:calculated   - Schedule calculation complete
- agent:notification    - Agent notification/suggestion
```

## AI Agent Architecture

### Agent Flow

```
User Input (Natural Language)
        ↓
┌───────────────────┐
│  NLP Processor    │ - Intent classification
│                   │ - Entity extraction
│                   │ - Context understanding
└───────────────────┘
        ↓
┌───────────────────┐
│Agent Orchestrator │ - Route to appropriate agent
│                   │ - Manage multi-agent coordination
└───────────────────┘
        ↓
    ┌───┴───┬────────┬─────────┬──────────┐
    ▼       ▼        ▼         ▼          ▼
┌────────┐┌───────┐┌────────┐┌────────┐┌────────┐
│  Task  ││Schedule││Resource││  Risk  ││Report  │
│ Agent  ││ Agent  ││ Agent  ││ Agent  ││ Agent  │
└────────┘└───────┘└────────┘└────────┘└────────┘
    │       │        │         │          │
    └───┬───┴────────┴─────────┴──────────┘
        ▼
┌───────────────────┐
│ Execute Actions   │ - Call core services
│                   │ - Update database
│                   │ - Generate response
└───────────────────┘
        ↓
  Return Response to User
```

### Agent Responsibilities

**1. NLP Processor**
- Parse natural language input
- Extract entities (dates, names, numbers, etc.)
- Classify intent (create, update, query, etc.)
- Maintain conversation context

**2. Task Creation Agent**
- Create tasks from natural language
- Infer task attributes
- Handle batch task creation
- Set up dependencies automatically

**3. Scheduling Agent**
- Optimize project schedules
- Resolve scheduling conflicts
- Suggest fast-tracking/crashing options
- What-if scenario analysis

**4. Resource Agent**
- Suggest resource allocation
- Detect over-allocation
- Recommend resource leveling
- Optimize resource utilization

**5. Risk Agent**
- Identify project risks
- Analyze schedule delays
- Assess resource conflicts
- Suggest mitigation strategies

**6. Reporting Agent**
- Generate custom reports
- Answer analytical queries
- Create visualizations
- Provide insights and recommendations

## Critical Path Method (CPM) Algorithm

```python
def calculate_schedule(project_id):
    """
    CPM Algorithm Implementation
    """
    # 1. Forward Pass - Calculate Early Dates
    for task in topological_sort(tasks):
        if is_start_task(task):
            task.early_start = project.start_date
        else:
            task.early_start = max(
                pred.early_finish + lag 
                for pred in task.predecessors
            )
        task.early_finish = task.early_start + task.duration
    
    # 2. Backward Pass - Calculate Late Dates
    project.finish_date = max(task.early_finish for task in tasks)
    for task in reverse_topological_sort(tasks):
        if is_end_task(task):
            task.late_finish = project.finish_date
        else:
            task.late_finish = min(
                succ.late_start - lag
                for succ in task.successors
            )
        task.late_start = task.late_finish - task.duration
    
    # 3. Calculate Float and Critical Path
    for task in tasks:
        task.total_float = task.late_start - task.early_start
        task.is_critical = (task.total_float == 0)
    
    return schedule
```

## Security Architecture

### Authentication & Authorization
- **JWT tokens** for API authentication
- **OAuth 2.0** for third-party integrations
- **RBAC** (Role-Based Access Control)
- **Row-level security** in database

### Data Protection
- Encryption at rest (database encryption)
- Encryption in transit (TLS 1.3)
- API key encryption for external services
- PII data masking in logs

### Security Best Practices
- Rate limiting on API endpoints
- Input validation and sanitization
- SQL injection prevention (parameterized queries)
- XSS protection
- CORS configuration
- Security headers (CSP, HSTS, etc.)

## Deployment Architecture

### Development Environment
```
docker-compose.yml
├── frontend (React dev server)
├── backend (FastAPI with hot reload)
├── postgres
├── redis
└── adminer (DB admin)
```

### Production Environment
```
Kubernetes Cluster
├── Frontend Pods (Nginx + React build)
├── Backend Pods (Uvicorn workers)
├── PostgreSQL (Managed service)
├── Redis (Managed service)
├── Ingress (Load balancer)
└── Auto-scaling policies
```

## Performance Optimization

### Backend
- Database indexing (B-tree, GiST for scheduling)
- Query optimization and EXPLAIN analysis
- Connection pooling (SQLAlchemy)
- Caching frequently accessed data (Redis)
- Async operations for I/O-bound tasks
- Batch processing for bulk operations

### Frontend
- Code splitting and lazy loading
- Memoization (React.memo, useMemo)
- Virtual scrolling for large lists
- Debouncing user inputs
- Optimistic UI updates
- Service workers for offline support

### AI/LLM
- Response caching for similar queries
- Streaming responses for better UX
- Prompt optimization to reduce tokens
- Fallback to local models when possible

## Monitoring & Observability

### Metrics
- API latency (p50, p95, p99)
- Schedule calculation time
- AI response time
- Database query performance
- Error rates
- User engagement metrics

### Logging
- Structured logging (JSON format)
- Log levels (DEBUG, INFO, WARNING, ERROR)
- Centralized logging (ELK stack)
- Audit logs for compliance

### Alerting
- API downtime alerts
- Database connection issues
- AI service failures
- Performance degradation
- Security incidents

## Scalability Considerations

### Horizontal Scaling
- Stateless backend services
- Load balancing across multiple instances
- Database read replicas
- Distributed caching

### Vertical Scaling
- Optimize database queries
- Increase compute resources
- Memory optimization

### Data Partitioning
- Partition by project ID
- Archive completed projects
- Time-based partitioning for logs

## Future Enhancements

1. **Multi-language support** - i18n for global users
2. **Mobile apps** - React Native for iOS/Android
3. **Advanced analytics** - ML-based predictions
4. **Integration marketplace** - Connect to Jira, MS Project, etc.
5. **Collaboration features** - Real-time multi-user editing
6. **Voice interface** - Voice commands for hands-free operation
7. **Custom AI agents** - User-defined automation
8. **Blockchain** - Immutable audit trail

---

**Document Version:** 1.0  
**Last Updated:** 2025-10-16  
**Next Review:** Phase 2 completion
