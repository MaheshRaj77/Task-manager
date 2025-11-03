# Task Manager Backend - Complete Setup Guide

## ✅ What Has Been Created

### 1. **Project Structure**

```
backend/
├── app/
│   ├── api/
│   │   └── v1/
│   │       └── endpoints/
│   │           ├── __init__.py
│   │           ├── auth.py
│   │           ├── projects.py
│   │           └── tasks.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   ├── security.py
│   │   └── websocket.py
│   ├── crud/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── project.py
│   │   └── task.py
│   ├── db/
│   │   ├── __init__.py
│   │   └── mongodb.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── models.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── schemas.py
│   ├── __init__.py
│   └── main.py
├── tests/
├── requirements.txt
├── .env
└── README.md (to be created)
```

### 2. **Core Components Implemented**

#### **Database (MongoDB)**

- ✅ Async MongoDB connection via Motor
- ✅ Connection pooling and lifecycle management
- ✅ Database initialization and verification

#### **Security & Authentication**

- ✅ Password hashing with bcrypt
- ✅ JWT token generation and validation
- ✅ Bearer token authentication
- ✅ Role-based access control (user ownership checks)

#### **Data Models**

- ✅ User model (email, name, hashed_password, timestamps)
- ✅ Project model (name, description, user_id, timestamps)
- ✅ Task model (title, description, status, priority, assigned_to, timestamps)
- ✅ Comment model (task_id, user_id, text, timestamps)

#### **API Schemas (Pydantic)**

- ✅ Request validation (UserCreate, ProjectCreate, TaskCreate, etc.)
- ✅ Response models with proper serialization
- ✅ Field validation (email, password strength, lengths)

#### **CRUD Operations**

- ✅ User: create, get by email, get by ID
- ✅ Project: create, read, update, delete, list by user
- ✅ Task: create, read, update, delete, list by project

#### **API Endpoints**

**Authentication (`/api/v1/auth/`)**

- `POST /register` - Create new user account
- `POST /login` - Authenticate and get JWT token
- `GET /me` - Get current authenticated user

**Projects (`/api/v1/projects/`)**

- `POST /` - Create project
- `GET /` - List user's projects
- `GET /{project_id}` - Get project details
- `PUT /{project_id}` - Update project
- `DELETE /{project_id}` - Delete project

**Tasks (`/api/v1/projects/{project_id}/tasks/`)**

- `POST /` - Create task
- `GET /` - List project tasks
- `GET /{task_id}` - Get task details
- `PUT /{task_id}` - Update task
- `DELETE /{task_id}` - Delete task

#### **Real-Time Support**

- ✅ WebSocket manager for real-time updates
- ✅ Broadcast messaging system
- ✅ Project-specific broadcasts

#### **Middleware & Configuration**

- ✅ CORS middleware (frontend integration ready)
- ✅ Environment configuration (Pydantic Settings)
- ✅ Health check endpoint
- ✅ Error handling

---

## 🚀 Setup Instructions

### Step 1: Navigate to Backend Directory

```bash
cd /Users/mahesh/Project/Task-manager/backend
```

### Step 2: Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure MongoDB

**Option A: Use MongoDB Atlas (Cloud - Recommended)**

1. Go to [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
2. Create a free account
3. Create a new cluster
4. Get connection string: `mongodb+srv://username:password@cluster.mongodb.net/task_manager?retryWrites=true&w=majority`

**Option B: Use Local MongoDB**

1. Install MongoDB: `brew install mongodb-community`
2. Start MongoDB: `brew services start mongodb-community`
3. Connection string: `mongodb://localhost:27017/task_manager`

### Step 5: Update `.env` File

```env
# MongoDB
MONGODB_URL=mongodb+srv://username:password@cluster.mongodb.net/task_manager?retryWrites=true&w=majority

# JWT
SECRET_KEY=your-super-secret-key-change-this-in-production-to-a-long-random-string
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# CORS
FRONTEND_URL=http://localhost:3000

# Server
DEBUG=True
```

### Step 6: Start Backend Server

```bash
uvicorn app.main:app --reload
```

Backend will be available at:

- **API**: `http://localhost:8000`
- **API Docs**: `http://localhost:8000/docs` (Swagger UI)
- **WebSocket**: `ws://localhost:8000/ws`

---

## 📖 API Documentation

### Testing with Swagger UI

1. Start the backend server
2. Go to `http://localhost:8000/docs`
3. All endpoints are documented and testable directly

### Testing with cURL

**Register User**

```bash
curl -X POST "http://localhost:8000/api/v1/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "name": "John Doe",
    "password": "securepassword123"
  }'
```

**Login**

```bash
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "securepassword123"
  }'
```

**Get Current User** (requires token)

```bash
curl -X GET "http://localhost:8000/api/v1/auth/me" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

**Create Project**

```bash
curl -X POST "http://localhost:8000/api/v1/projects" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "My Project",
    "description": "Project description"
  }'
```

**List Projects**

```bash
curl -X GET "http://localhost:8000/api/v1/projects" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

---

## 🔄 Frontend-Backend Integration

### Environment Variables Alignment

**Frontend (.env.local):**

```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
NEXT_PUBLIC_WEBSOCKET_URL=ws://localhost:8000/ws
```

**Backend (.env):**

```env
FRONTEND_URL=http://localhost:3000
MONGODB_URL=mongodb://localhost:27017/task_manager
```

### Testing Full Flow

1. **Start MongoDB:**

   ```bash
   brew services start mongodb-community  # or use MongoDB Atlas
   ```

2. **Start Backend:**

   ```bash
   cd backend
   source venv/bin/activate
   uvicorn app.main:app --reload
   ```

3. **Start Frontend (in another terminal):**

   ```bash
   cd frontend
   npm run dev
   ```

4. **Test in Browser:**
   - Go to `http://localhost:3000`
   - Register a new account
   - Login
   - Create projects and tasks
   - Verify API calls in browser DevTools

---

## 🗄️ Database Schema

### Collections

**users**

```javascript
{
  _id: ObjectId,
  email: string (unique),
  name: string,
  hashed_password: string,
  created_at: datetime,
  updated_at: datetime
}
```

**projects**

```javascript
{
  _id: ObjectId,
  name: string,
  description: string,
  user_id: string,
  created_at: datetime,
  updated_at: datetime
}
```

**tasks**

```javascript
{
  _id: ObjectId,
  project_id: string,
  title: string,
  description: string,
  status: string (todo|in_progress|done),
  priority: string (low|medium|high),
  assigned_to: string (optional),
  created_at: datetime,
  updated_at: datetime
}
```

**comments**

```javascript
{
  _id: ObjectId,
  task_id: string,
  user_id: string,
  text: string,
  created_at: datetime,
  updated_at: datetime
}
```

---

## 🛡️ Security Features

### Password Security

- Bcrypt hashing with automatic salt generation
- Minimum 8 character requirement
- Never stored in plain text

### JWT Authentication

- 30-minute token expiration (configurable)
- HS256 signing algorithm
- Token validation on every protected endpoint

### Authorization

- User ownership checks on projects/tasks
- 403 Forbidden for unauthorized access
- 401 Unauthorized for invalid/expired tokens

### CORS Protection

- Whitelist frontend URL
- Credentials enabled
- Restricted HTTP methods

---

## 🔧 Configuration

All settings are in `app/core/config.py` using Pydantic Settings:

```python
mongodb_url: str          # MongoDB connection string
database_name: str        # Database name
secret_key: str          # JWT signing key
algorithm: str           # JWT algorithm (HS256)
access_token_expire_minutes: int  # Token lifetime
frontend_url: str        # CORS origin
debug: bool              # Debug mode
api_prefix: str          # API prefix (/api/v1)
```

---

## 📊 Performance Considerations

### Async Operations

- All database operations are async (Motor)
- Non-blocking I/O for better concurrency
- Supports thousands of concurrent connections

### Connection Pooling

- Motor automatically pools MongoDB connections
- Configurable via MONGODB_URL parameters

### Indexing

- Consider adding indexes to `users.email` for faster lookups
- Add composite index on `tasks.project_id` and `tasks.status`

---

## 🚢 Deployment

### Prepare for Production

1. **Update SECRET_KEY:**

   ```bash
   openssl rand -hex 32
   ```

2. **Update MONGODB_URL** to production cluster

3. **Set DEBUG=False**

4. **Update FRONTEND_URL** to production domain

5. **Use environment variables** instead of .env file

### Deploy on Render or Heroku

1. Push code to GitHub
2. Connect repository to Render/Heroku
3. Set environment variables in platform dashboard
4. Deploy

### Docker Support

Create `Dockerfile`:

```dockerfile
FROM python:3.10-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY app ./app

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

---

## 🧪 Testing

### Run Tests

```bash
pytest
```

### Test Coverage

```bash
pytest --cov=app
```

---

## 📋 Next Steps

### Phase 1: Core Features ✅ (Done)

- ✅ User authentication
- ✅ Project CRUD
- ✅ Task CRUD
- ✅ WebSocket foundation

### Phase 2: Enhancements (Ready)

- [ ] Comments endpoints
- [ ] Task status workflow
- [ ] Real-time WebSocket integration
- [ ] File upload endpoints

### Phase 3: Advanced Features

- [ ] Notifications system
- [ ] User invitations
- [ ] Task assignments workflow
- [ ] Activity logging

### Phase 4: Optimization

- [ ] Database indexing
- [ ] Query optimization
- [ ] Caching strategy
- [ ] Rate limiting

---

## 🐛 Troubleshooting

### "Could not resolve address for: cluster"

**Solution:** Check MongoDB Atlas IP whitelist or use correct connection string

### "401 Unauthorized"

**Solution:** Token expired or invalid. Login again to get new token.

### "CORS error when calling from frontend"

**Solution:** Update FRONTEND_URL in .env to match your frontend URL

### "WebSocket connection failed"

**Solution:** Ensure backend is running and check browser console for connection details

---

## 📚 Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Motor (Async MongoDB)](https://motor.readthedocs.io/)
- [Pydantic Validation](https://docs.pydantic.dev/)
- [JWT Authentication](https://tools.ietf.org/html/rfc7519)
- [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)

---

## ✨ API Features

- ✅ RESTful design
- ✅ JWT authentication
- ✅ Pydantic validation
- ✅ Auto-generated API docs (Swagger)
- ✅ CORS support
- ✅ WebSocket real-time support
- ✅ Async/await for performance
- ✅ Type hints throughout
- ✅ Error handling
- ✅ Database abstraction layer

---

**Backend is ready for development! Start the server and test with the frontend. 🚀**

_Last Updated: November 3, 2025_
