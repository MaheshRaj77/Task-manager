# 🎨 Project Architecture & Flow Diagrams

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        FRONTEND (Next.js)                        │
│                    http://localhost:3000                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌─────────────────┐      ┌──────────────────┐                  │
│  │  React Pages    │      │  Components      │                  │
│  │  - /login       │      │  - Button        │                  │
│  │  - /register    │      │  - Card          │                  │
│  │  - /projects    │      │  - Navbar        │                  │
│  │  - /projects/:id│      │  - TaskCard      │                  │
│  └────────┬────────┘      └────────┬─────────┘                  │
│           │                        │                             │
│           │    ┌──────────────────┴────────┐                    │
│           │    │                           │                    │
│  ┌────────▼────────┐      ┌────────────────▼──┐                │
│  │ AuthContext     │      │ Custom Hooks      │                │
│  │ (Auth State)    │      │ - useWebSocket    │                │
│  └────────┬────────┘      └─────────────────┬─┘                │
│           │                                  │                  │
│           └──────────────┬─────────────────┬─┘                  │
│                          │                 │                    │
│                 ┌────────▼─────────┐   ┌──▼──────────┐          │
│                 │ API Client       │   │ localStorage│          │
│                 │ (apiClient.ts)   │   │ (JWT Token) │          │
│                 └────────┬─────────┘   └─────────────┘          │
│                          │                                       │
│                          │ HTTP/HTTPS                           │
│                          │ Bearer Token                         │
│                          ▼                                       │
└─────────────────────────────────────────────────────────────────┘
                           │
                           │
                    HTTP REST API
                    (JSON/WebSocket)
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                      BACKEND (FastAPI)                          │
│                   http://localhost:8000                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │           FastAPI Routes (API Endpoints)                │  │
│  │  ┌─────────────┬─────────────┬──────────────────────┐  │  │
│  │  │   /auth     │  /projects  │  /projects/:id/tasks │  │  │
│  │  │             │             │  /comments            │  │  │
│  │  └─────────────┴─────────────┴──────────────────────┘  │  │
│  └────────────────────┬──────────────────────────────────┘  │
│                       │                                        │
│  ┌────────────────────▼──────────────────────────────────┐  │
│  │           CRUD Operations (app/crud/)                │  │
│  │  ┌─────────────┬─────────────┬────────────────────┐  │  │
│  │  │ user.py     │ project.py  │ task.py  comment.py│  │  │
│  │  └─────────────┴─────────────┴────────────────────┘  │  │
│  └────────────────────┬──────────────────────────────────┘  │
│                       │                                        │
│  ┌────────────────────▼──────────────────────────────────┐  │
│  │          Database Layer (Motor/Async)                │  │
│  └────────────────────┬──────────────────────────────────┘  │
│                       │                                        │
│                       ▼                                        │
└─────────────────────────────────────────────────────────────────┘
                        │
                        │
                  MongoDB Protocol
                        │
                        ▼
        ┌─────────────────────────────────┐
        │   MONGODB (Local or Atlas)      │
        │                                 │
        │  Collections:                   │
        │  - users                        │
        │  - projects                     │
        │  - tasks                        │
        │  - comments                     │
        │                                 │
        └─────────────────────────────────┘
```

---

## Authentication Flow

```
User at localhost:3000
        │
        ▼
    Register/Login Page
        │
        ├─────────────────────────────┐
        │                             │
        ▼                             ▼
    Register                      Login
    ┌──────────────┐          ┌──────────────┐
    │ POST /register│          │ POST /login  │
    │ (email,name,  │          │ (email,      │
    │  password)    │          │  password)   │
    └──────┬───────┘          └──────┬───────┘
           │                         │
           ▼                         ▼
    ┌─────────────────────────────────────┐
    │  Backend: Validate Input            │
    │  - Check email not exists           │
    │  - Hash password (bcrypt)           │
    │  - Create user in DB                │
    └────────────────┬────────────────────┘
                     │
                     ▼
    ┌─────────────────────────────────────┐
    │  Generate JWT Token                 │
    │  - user_id in payload               │
    │  - 30 min expiration                │
    │  - HS256 signature                  │
    └────────────────┬────────────────────┘
                     │
                     ▼
    ┌─────────────────────────────────────┐
    │  Return Response                    │
    │  {                                  │
    │    "user": {...},                   │
    │    "access_token": "jwt...",        │
    │    "token_type": "bearer"           │
    │  }                                  │
    └────────────────┬────────────────────┘
                     │
    ┌────────────────▼────────────────────┐
    │  Frontend: Store Token              │
    │  - localStorage.setItem(             │
    │      "authToken", access_token)    │
    │  - Update AuthContext               │
    │  - Set user in state                │
    └────────────────┬────────────────────┘
                     │
                     ▼
    ┌─────────────────────────────────────┐
    │  Redirect to /projects              │
    │  User now authenticated             │
    └─────────────────────────────────────┘
```

---

## API Request/Response Flow

```
Frontend Component
        │
        ▼
    ┌──────────────────────────┐
    │ import { apiClient }     │
    │ const response =         │
    │   await projectApi.      │
    │   getProjects()          │
    └────────────┬─────────────┘
                 │
                 ▼
    ┌──────────────────────────────────────┐
    │ API Client: apiCall()                │
    │ 1. Get token from localStorage       │
    │ 2. Add Authorization header:         │
    │    "Bearer {token}"                  │
    │ 3. Prepare request body              │
    │ 4. Call fetch()                      │
    └────────────┬─────────────────────────┘
                 │
                 │ HTTP GET /api/v1/projects
                 │ Authorization: Bearer jwt...
                 │
                 ▼
    ┌──────────────────────────────────────┐
    │ Backend: Route Handler               │
    │ @app.get("/projects")                │
    │ async def list_projects(...)         │
    └────────────┬─────────────────────────┘
                 │
                 ▼
    ┌──────────────────────────────────────┐
    │ Dependency Injection                 │
    │ get_current_user(token)              │
    │ 1. Extract token from header         │
    │ 2. Decode JWT                        │
    │ 3. Get user_id from payload          │
    │ 4. Check user exists                 │
    │ 5. Return UserResponse               │
    └────────────┬─────────────────────────┘
                 │
                 ▼
    ┌──────────────────────────────────────┐
    │ Route Handler Executes               │
    │ 1. Call projectApi.get_user_projects │
    │    (current_user.id)                 │
    │ 2. Format response                   │
    │ 3. Return JSON                       │
    └────────────┬─────────────────────────┘
                 │
                 │ HTTP 200 OK
                 │ [
                 │   {
                 │     "id": "...",
                 │     "name": "Project",
                 │     ...
                 │   }
                 │ ]
                 │
                 ▼
    ┌──────────────────────────────────────┐
    │ Frontend: Handle Response            │
    │ 1. Check status code                 │
    │ 2. Parse JSON                        │
    │ 3. Update state                      │
    │ 4. Re-render component               │
    │ 5. Display projects to user          │
    └──────────────────────────────────────┘
```

---

## WebSocket Real-Time Flow

```
Frontend Browser              Backend Server
        │                             │
        │  1. Open WebSocket          │
        ├────────/ws───────────────────>
        │                             │
        │                   2. Accept & Register
        │                   manager.connect(ws)
        │                             │
        │<──────{data}────────────────┤
        │  3. Send/Receive messages   │
        │────────{data}───────────────>
        │                             │
        │  4. Broadcast to all        │
        │<──────{data}────────────────┤
        │  (from other clients)       │
        │                             │
        │  5. Close connection        │
        ├────────close───────────────>
        │                             │
        │              6. Cleanup
        │              manager.disconnect(ws)
        │                             │
```

---

## Data Flow for Creating a Task

```
User Action: Click "Create Task" Button
        │
        ▼
┌──────────────────────┐
│ Task Form Component  │
│ - title input        │
│ - description input  │
│ - priority select    │
└────────────┬─────────┘
             │
             ▼
    ┌─────────────────┐
    │ Form Validation │
    │ - Check inputs  │
    │ - Show errors   │
    └────────┬────────┘
             │
             ▼
    ┌──────────────────────────────┐
    │ apiClient.taskApi.createTask(│
    │   projectId,                 │
    │   {title, description, ...}  │
    │ )                            │
    └────────┬────────────────────┘
             │
             │ HTTP POST
             │ /api/v1/projects/:id/tasks
             │ {title, description, priority}
             │
             ▼
    ┌─────────────────────────────────────┐
    │ Backend: POST /projects/:id/tasks   │
    │ 1. Verify user authenticated       │
    │ 2. Check project ownership         │
    │ 3. Validate input with Pydantic    │
    │ 4. Create TaskModel                │
    │ 5. Insert into MongoDB             │
    │ 6. Broadcast via WebSocket         │
    │ 7. Return created task             │
    └────────┬─────────────────────────────┘
             │
             │ HTTP 201 Created
             │ {
             │   "id": "...",
             │   "title": "New Task",
             │   "status": "todo",
             │   "priority": "medium",
             │   ...
             │ }
             │
             ▼
    ┌──────────────────────────────┐
    │ Frontend: Handle Response    │
    │ 1. Add task to state         │
    │ 2. Clear form inputs         │
    │ 3. Show success message      │
    │ 4. Re-render task list       │
    │ 5. Show new task with        │
    │    animations/styles         │
    └──────────────────────────────┘
             │
             ▼
    ┌──────────────────────────────┐
    │ WebSocket: Broadcast Update  │
    │ All connected clients        │
    │ receive new task data        │
    │ and update in real-time      │
    └──────────────────────────────┘
```

---

## Authorization Check Example

```
Request comes to protected endpoint
        │
        ▼
┌────────────────────────────────────┐
│ Extract Bearer Token from Header   │
│ "Authorization: Bearer jwt..."     │
└────────────┬─────────────────────┘
             │
             ▼
┌────────────────────────────────────┐
│ Decode JWT Token                   │
│ - Verify signature with SECRET_KEY │
│ - Extract payload                  │
│ - Get user_id from "sub" claim     │
└────────────┬─────────────────────┘
             │
        ┌────┴─────────────┐
        │                  │
        ▼                  ▼
   Valid Token       Invalid Token
        │                  │
        ▼                  ▼
┌────────────────┐ ┌─────────────────────┐
│ Get user from  │ │ Return 401          │
│ database by ID │ │ Unauthorized        │
│                │ │                     │
│ User exists?   │ │ Error: Invalid      │
└────┬───────┬──┘ │ or expired token    │
     │       │    └─────────────────────┘
    No       Yes
     │        │
     ▼        ▼
┌────────┐ ┌──────────────────────┐
│ 401    │ │ Return UserResponse  │
│ Error  │ │ {id, email, name}    │
└────────┘ └─────────┬────────────┘
                     │
                     ▼
                ┌────────────────┐
                │ Execute        │
                │ Protected      │
                │ Endpoint       │
                │                │
                │ Check Resource │
                │ Ownership:     │
                │ Is user_id ==  │
                │ resource.user? │
                │                │
                └────┬───────┬───┘
                     │       │
                    No       Yes
                     │       │
                     ▼       ▼
            ┌──────────────┐ ┌──────────────┐
            │ 403 Forbidden│ │ Return Data  │
            │ Not Authorized│ │ 200 OK       │
            └──────────────┘ └──────────────┘
```

---

## Database Query Examples

### User Registration Flow

```mongodb
// 1. Check if email exists
db.users.findOne({ email: "user@example.com" })

// 2. If not, insert new user
db.users.insertOne({
  _id: ObjectId(),
  email: "user@example.com",
  name: "User Name",
  hashed_password: "$2b$12$...",  // bcrypt hash
  created_at: ISODate(...),
  updated_at: ISODate(...)
})

// 3. Response includes inserted_id
```

### Project Listing Flow

```mongodb
// Get all projects for user
db.projects.find({ user_id: "user_123" })
// Returns:
// [
//   { _id, name, description, user_id, created_at, updated_at },
//   ...
// ]
```

### Task Creation Flow

```mongodb
// 1. Verify project exists and belongs to user
db.projects.findOne({
  _id: "project_123",
  user_id: "user_123"
})

// 2. If verified, insert task
db.tasks.insertOne({
  _id: ObjectId(),
  project_id: "project_123",
  title: "Task Title",
  description: "Task description",
  status: "todo",
  priority: "medium",
  assigned_to: null,
  created_at: ISODate(...),
  updated_at: ISODate(...)
})
```

---

## Error Handling Flow

```
Request arrives with error
        │
        ▼
┌──────────────────────────────┐
│ Validation Layer             │
│ (Pydantic Schemas)           │
└────────────┬─────────────────┘
             │
        ┌────┴──────────┐
        │               │
        ▼               ▼
   Valid          Invalid
        │               │
        │               ▼
        │        ┌─────────────────────┐
        │        │ 422 Unprocessable   │
        │        │ Entity              │
        │        │                     │
        │        │ Return validation   │
        │        │ errors              │
        │        └─────────────────────┘
        │
        ▼
┌──────────────────────────────┐
│ Authentication Check         │
│ (get_current_user)           │
└────────────┬─────────────────┘
             │
        ┌────┴──────────────────┐
        │                       │
        ▼                       ▼
   Authenticated          Not Authenticated
        │                       │
        │                       ▼
        │        ┌──────────────────────────┐
        │        │ 401 Unauthorized         │
        │        │ Invalid/expired token    │
        │        └──────────────────────────┘
        │
        ▼
┌──────────────────────────────┐
│ Authorization Check          │
│ (user ownership)             │
└────────────┬─────────────────┘
             │
        ┌────┴──────────────┐
        │                   │
        ▼                   ▼
   Authorized          Not Authorized
        │                   │
        │                   ▼
        │        ┌──────────────────────┐
        │        │ 403 Forbidden        │
        │        │ Access denied        │
        │        └──────────────────────┘
        │
        ▼
┌──────────────────────────────┐
│ Business Logic               │
│ (CRUD operations)            │
└────────────┬─────────────────┘
             │
        ┌────┴──────────────┐
        │                   │
        ▼                   ▼
    Success            Error
        │                   │
        │                   ▼
        │        ┌──────────────────────┐
        │        │ 400 Bad Request      │
        │        │ 404 Not Found        │
        │        │ 409 Conflict         │
        │        │ 500 Server Error     │
        │        └──────────────────────┘
        │
        ▼
┌──────────────────────────────┐
│ 200/201 Success Response     │
│ Return data                  │
└──────────────────────────────┘
```

---

## Project Structure Visualization

```
task-manager/
│
├── frontend/ (Next.js App)
│   ├── Layout → Pages → Components
│   ├── AuthContext (Global State)
│   ├── apiClient (Centralized API)
│   ├── Custom Hooks (useWebSocket)
│   └── Types (TypeScript)
│
└── backend/ (FastAPI App)
    ├── main.py (App Setup)
    ├── Routes (Endpoints)
    │   └── Dependency Injection (Auth)
    ├── CRUD (Database Layer)
    │   └── Models (Data Structure)
    ├── Schemas (Validation)
    ├── Core (Security, Config)
    ├── DB (MongoDB Connection)
    └── MongoDB (Data Storage)
```

---

## Deployment Architecture

```
Production Environment:

┌─────────────────────────┐
│   Users (Internet)      │
└────────────┬────────────┘
             │
             ▼
     ┌───────────────┐
     │ DNS/CDN       │
     └───┬───────┬───┘
         │       │
    ┌────▼───┐   │
    │ Vercel │   │
    │        │   │
    │Next.js │   │
    │App     │   │
    └────┬───┘   │
         │       │
    ┌────▼───────▼────┐
    │  HTTPS Traffic   │
    └────┬─────────────┘
         │
     ┌───▼──────────┐
     │ Render/      │
     │ Railway      │
     │              │
     │ FastAPI App  │
     └───┬──────────┘
         │
    ┌────▼────────────────┐
    │ MongoDB Atlas       │
    │ (Cloud Database)    │
    │                     │
    │ Collections:        │
    │ - users             │
    │ - projects          │
    │ - tasks             │
    │ - comments          │
    └─────────────────────┘
```

---

**All systems connected and ready to go! 🎉**

_Last Updated: November 3, 2025_
