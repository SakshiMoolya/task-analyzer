# Smart Task Analyzer

## AI-Powered Task Prioritization for Maximum Productivity

*Singularium Internship Assignment 2025*

A comprehensive task management application that uses intelligent algorithms to prioritize tasks based on urgency, importance, effort, and dependencies. Features multiple prioritization strategies and visual tools like Eisenhower Matrix and dependency graphs.

## Features

- **Multi-Strategy Task Prioritization**: Choose from 4 different algorithms:
  - Smart Balance: Balanced scoring with all factors
  - Fastest Wins: Prioritize quick tasks
  - High Impact: Focus on important tasks
  - Deadline Driven: Urgent tasks first

- **Eisenhower Matrix**: Categorize tasks into 4 quadrants (Do First, Schedule, Delegate, Eliminate)

- **Dependency Graph**: Visualize task relationships and detect circular dependencies

- **Task Management**: Add, view, and manage tasks with CRUD operations

- **Real-time Analysis**: Instant prioritization with detailed explanations

- **Responsive UI**: Clean, modern interface with intuitive controls

## Folder Structure

```
task-analyzer/
├── backend/                    # Django backend application
│   ├── manage.py              # Django management script
│   ├── taskanalyzer/          # Main Django project
│   │   ├── settings.py        # Project settings
│   │   ├── urls.py           # Main URL configuration
│   │   └── wsgi.py           # WSGI configuration
│   └── tasks/                 # Task management app
│       ├── models.py          # Database models
│       ├── views.py           # API views
│       ├── serializers.py     # DRF serializers
│       ├── scoring.py         # Scoring algorithms
│       ├── urls.py           # App URL configuration
│       ├── tests/             # Unit tests
│       └── migrations/        # Database migrations
├── frontend/                  # Frontend application
│   ├── index.html            # Main HTML page
│   ├── styles.css            # CSS styles
│   └── script.js             # JavaScript functionality
├── requirements.txt           # Python dependencies
├── .gitignore                # Git ignore rules
└── README.md                 # This file
```

## Installation & Setup

### Prerequisites

- Python 3.8+
- pip package manager

### Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run database migrations:**
   ```bash
   python manage.py migrate
   ```

4. **Start the Django development server:**
   ```bash
   python manage.py runserver
   ```

   The backend will be available at `http://127.0.0.1:8000`

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Open index.html in your browser:**
   - Simply open `index.html` in any modern web browser
   - Or serve it with a local server for better experience

## Connecting Frontend with Backend

The frontend automatically connects to the backend API at `http://127.0.0.1:8000`. Make sure both servers are running simultaneously.

- Backend serves the API endpoints under `/api/tasks/`
- Frontend makes AJAX requests to these endpoints
- CORS is configured to allow cross-origin requests from localhost

## How the Scoring Algorithm Works

The task prioritization algorithm is the core intelligence of the Smart Task Analyzer. It calculates priority scores using a weighted combination of four key factors: urgency, importance, effort, and dependencies. The algorithm supports multiple strategies to adapt to different user preferences and work styles.

### Core Components

#### 1. **Urgency Calculation**
Urgency is determined by the time remaining until the due date:
- Tasks past their due date receive maximum urgency (15 points)
- Tasks due within 7 days receive scaled urgency (0-10 points)
- Tasks with no valid due date default to 7 days from today

#### 2. **Importance Weighting**
Importance is a user-defined value from 1-10, directly contributing to the priority score based on the selected strategy.

#### 3. **Effort Assessment**
Effort is measured by estimated hours (1-20 hours). The algorithm inverts this value so that quicker tasks receive higher scores, encouraging completion of smaller, achievable tasks.

#### 4. **Dependency Analysis**
The algorithm considers how many other tasks depend on the current task. Tasks that are prerequisites for multiple other tasks receive higher priority to prevent bottlenecks.

### Scoring Formula

For the **Smart Balance** strategy (default):
```
Priority Score = (Urgency × 0.4) + (Importance × 0.3) + ((10 - Effort/2) × 0.2) + (Dependency Count × 3 × 0.1)
```

Where:
- **Urgency**: 0-15 points based on time to deadline
- **Importance**: 1-10 points as set by user
- **Effort**: Inverted scale (higher score for lower effort)
- **Dependencies**: 3 points per dependent task

### Strategy Variations

#### Fastest Wins Strategy
```
Priority Score = 10 - (Effort / 2)
```
Focuses solely on task duration, prioritizing quick wins to build momentum.

#### High Impact Strategy
```
Priority Score = Importance × 2
```
Emphasizes user-defined importance, ideal for strategic planning.

#### Deadline Driven Strategy
```
Priority Score = max(0, 10 - Days Until Due)
```
Pure time-based prioritization for urgent deadline management.

### Algorithm Benefits

1. **Balanced Approach**: Smart Balance considers all factors for comprehensive prioritization
2. **Flexibility**: Multiple strategies adapt to different work contexts
3. **Dependency Awareness**: Prevents scheduling conflicts by considering task relationships
4. **Time Sensitivity**: Automatically adjusts urgency as deadlines approach
5. **User Control**: Importance weighting allows personal prioritization preferences

### Edge Cases Handled

- Invalid date formats default to 7 days from today
- Importance values are clamped to 1-10 range
- Effort values are clamped to 1-20 hours
- Circular dependencies are detected and flagged
- Empty task lists are handled gracefully

The algorithm processes tasks in real-time, providing instant feedback with detailed explanations for each priority score. This transparency helps users understand and trust the recommendations.

## Design Decisions

### Backend Architecture
- **Django REST Framework**: Chosen for rapid API development, built-in authentication, and extensive ecosystem
- **SQLite Database**: Simple, file-based database suitable for development and small-scale deployment
- **Modular App Structure**: Tasks functionality separated into dedicated Django app for maintainability

### Frontend Design
- **Vanilla JavaScript**: No framework dependencies for simplicity and fast loading
- **Responsive CSS**: Mobile-first design with modern CSS features
- **Progressive Enhancement**: Core functionality works without JavaScript

### Algorithm Design
- **Weighted Scoring**: Flexible system allowing strategy customization
- **Strategy Pattern**: Multiple algorithms encapsulated for easy extension
- **Dependency Graph**: DFS-based cycle detection for robust relationship analysis

### Security Considerations
- CORS configuration for development (restrict in production)
- Input validation through DRF serializers
- No authentication implemented (would be needed for production)

## Time Spent on Each Section

- **Backend Development**: 15 hours
  - Django project setup and configuration
  - API endpoint implementation
  - Scoring algorithm development
  - Database modeling and migrations

- **Frontend Development**: 12 hours
  - HTML structure and responsive design
  - JavaScript functionality and API integration
  - CSS styling and animations
  - User experience optimization

- **Algorithm Design**: 8 hours
  - Research and planning of scoring formulas
  - Implementation of multiple strategies
  - Testing and refinement of calculations

- **Testing**: 6 hours
  - Unit test development
  - API endpoint testing
  - Integration testing

- **Documentation**: 4 hours
  - README writing
  - Code commenting
  - API documentation

**Total Time**: 45 hours

## Bonus Tasks Attempted

### ✅ Dependency Resolution
- Implemented DFS-based cycle detection algorithm
- Visual dependency graph generation
- Warning system for circular dependencies

### ✅ Eisenhower Matrix
- Task categorization into 4 quadrants
- Visual matrix display
- Urgency/importance analysis

### ✅ Multiple Scoring Strategies
- 4 different prioritization algorithms
- Strategy selection UI
- Real-time switching between strategies

### ✅ Advanced Visualizations
- Interactive dependency graphs
- Color-coded priority indicators
- Responsive matrix layouts

## Future Improvements

### High Priority
- **User Authentication**: Add user accounts and session management
- **Database Persistence**: Replace demo data with full CRUD operations
- **Task Categories/Tags**: Organize tasks by project or type
- **Recurring Tasks**: Support for repeated task scheduling

### Medium Priority
- **Advanced Filtering**: Filter tasks by date ranges, priority levels, categories
- **Bulk Operations**: Import/export tasks, batch editing
- **Notifications**: Due date reminders and progress alerts
- **Mobile App**: React Native or Flutter implementation

### Low Priority
- **Collaboration Features**: Multi-user task sharing and assignment
- **Time Tracking**: Actual vs estimated time logging
- **Analytics Dashboard**: Productivity metrics and trends
- **Integration APIs**: Connect with calendar, email, and project management tools

### Technical Improvements
- **GraphQL API**: More flexible data fetching
- **Real-time Updates**: WebSocket support for live collaboration
- **Caching Layer**: Redis for improved performance
- **Containerization**: Docker deployment setup

## API Endpoint Explanations

### Task Analysis
`POST /api/tasks/analyze/`
Analyzes a list of tasks and returns prioritized results.

**Request Body:**
```json
{
  "tasks": [
    {
      "id": "1",
      "title": "Fix login bug",
      "duedate": "2025-11-30",
      "estimatedhours": 3,
      "importance": 8,
      "dependencies": []
    }
  ],
  "strategy": "smart_balance"
}
```

**Response:**
```json
{
  "tasks": [
    {
      "id": "1",
      "title": "Fix login bug",
      "duedate": "2025-11-30",
      "estimatedhours": 3,
      "importance": 8,
      "dependencies": [],
      "priority_score": 12.5,
      "explanation": "Priority score: 12.5 | Strategy: smart_balance"
    }
  ]
}
```

### Get Top 3 Suggestions
`GET /api/tasks/suggest/`
Returns the top 3 prioritized tasks for today.

**Response:**
```json
{
  "top_tasks": [
    {
      "id": "1",
      "title": "Fix login bug",
      "duedate": "2025-11-30",
      "estimatedhours": 3,
      "importance": 8,
      "dependencies": [],
      "priority_score": 12.5,
      "explanation": "Priority score: 12.5 | Strategy: smart_balance"
    }
  ],
  "message": "Top 3 tasks for today (2025-01-15)"
}
```

### Eisenhower Matrix
`POST /api/tasks/matrix/`
Categorizes tasks into Eisenhower Matrix quadrants.

**Request Body:**
```json
{
  "tasks": [
    {
      "id": "1",
      "title": "Fix login bug",
      "duedate": "2025-11-30",
      "estimatedhours": 3,
      "importance": 8,
      "dependencies": []
    }
  ]
}
```

**Response:**
```json
{
  "do_first": [
    {
      "id": "1",
      "title": "Fix login bug",
      "duedate": "2025-11-30",
      "estimatedhours": 3,
      "importance": 8,
      "dependencies": []
    }
  ],
  "schedule": [],
  "delegate": [],
  "eliminate": []
}
```

### Dependency Graph
`POST /api/tasks/dependencies/`
Generates dependency graph data with cycle detection.

**Request Body:**
```json
{
  "tasks": [
    {
      "id": "1",
      "title": "Task 1",
      "duedate": "2025-11-30",
      "estimatedhours": 3,
      "importance": 8,
      "dependencies": ["2"]
    },
    {
      "id": "2",
      "title": "Task 2",
      "duedate": "2025-12-01",
      "estimatedhours": 5,
      "importance": 6,
      "dependencies": []
    }
  ]
}
```

**Response:**
```json
{
  "nodes": [
    {
      "id": "1",
      "label": "Task 1",
      "group": "normal"
    },
    {
      "id": "2",
      "label": "Task 2",
      "group": "normal"
    }
  ],
  "edges": [
    {
      "from": "1",
      "to": "2",
      "label": "depends on"
    }
  ],
  "cycles": [],
  "warnings": []
}
```

### Task CRUD Operations
- `POST /api/tasks/add-task/` - Create new task
- `GET /api/tasks/get-tasks/` - Retrieve all tasks
- `PUT /api/tasks/update-task/<id>/` - Update existing task
- `DELETE /api/tasks/delete-task/<id>/` - Delete task

## Example Inputs & Outputs

### Single Task Analysis
**Input:**
```json
{
  "tasks": [
    {
      "id": "1",
      "title": "Complete project proposal",
      "duedate": "2025-01-20",
      "estimatedhours": 8,
      "importance": 9,
      "dependencies": []
    }
  ],
  "strategy": "smart_balance"
}
```

**Output:**
```json
{
  "tasks": [
    {
      "id": "1",
      "title": "Complete project proposal",
      "duedate": "2025-01-20",
      "estimatedhours": 8,
      "importance": 9,
      "dependencies": [],
      "priority_score": 14.2,
      "explanation": "Priority score: 14.2 | Strategy: smart_balance"
    }
  ]
}
```

### Bulk Task Analysis
**Input:**
```json
{
  "tasks": [
    {
      "id": "1",
      "title": "Fix critical bug",
      "duedate": "2025-01-16",
      "estimatedhours": 2,
      "importance": 10,
      "dependencies": []
    },
    {
      "id": "2",
      "title": "Update documentation",
      "duedate": "2025-01-25",
      "estimatedhours": 4,
      "importance": 6,
      "dependencies": ["1"]
    },
    {
      "id": "3",
      "title": "Code review",
      "duedate": "2025-01-18",
      "estimatedhours": 1,
      "importance": 7,
      "dependencies": []
    }
  ],
  "strategy": "fastest_wins"
}
```

**Output:**
```json
{
  "tasks": [
    {
      "id": "3",
      "title": "Code review",
      "duedate": "2025-01-18",
      "estimatedhours": 1,
      "importance": 7,
      "dependencies": [],
      "priority_score": 9.0,
      "explanation": "Priority score: 9.0 | Strategy: fastest_wins"
    },
    {
      "id": "1",
      "title": "Fix critical bug",
      "duedate": "2025-01-16",
      "estimatedhours": 2,
      "importance": 10,
      "dependencies": [],
      "priority_score": 9.0,
      "explanation": "Priority score: 9.0 | Strategy: fastest_wins"
    },
    {
      "id": "2",
      "title": "Update documentation",
      "duedate": "2025-01-25",
      "estimatedhours": 4,
      "importance": 6,
      "dependencies": ["1"],
      "priority_score": 8.0,
      "explanation": "Priority score: 8.0 | Strategy: fastest_wins"
    }
  ]
}
```

## Screenshots

### Main Interface
<img width="1657" height="947" alt="Screenshot 2025-11-28 154851" src="https://github.com/user-attachments/assets/98c18455-da06-4dae-9241-9f598185e32c" />
<img width="1642" height="942" alt="Screenshot 2025-11-28 154910" src="https://github.com/user-attachments/assets/4f3aac8c-82e0-48e2-bd0f-556dc69136c9" />
<img width="1233" height="919" alt="Screenshot 2025-11-28 154930" src="https://github.com/user-attachments/assets/273105b7-ce71-4f30-a4c3-fc6d7019ebef" />


### Analysis Results
<img width="1129" height="701" alt="Screenshot 2025-11-28 154947" src="https://github.com/user-attachments/assets/8d511c3b-b48f-41dd-85b9-f33fe9452f28" />


### Eisenhower Matrix
<img width="1135" height="714" alt="Screenshot 2025-11-28 155000" src="https://github.com/user-attachments/assets/8cd9dce9-db83-4156-b7e0-36099b12747c" />



---

*Built with Django, Django REST Framework, and vanilla JavaScript*
