# 🚀 Task Manager - Quick Reference

## Project Overview

A full-stack collaborative task management platform with real-time updates.

| Component | Technology | Port    | Status          |
| --------- | ---------- | ------- | --------------- |
| Frontend  | Next.js 14 | 3000    | ✅ Complete     |
| Backend   | FastAPI    | 8000    | ✅ Complete     |
| Database  | MongoDB    | -       | ⚙️ Setup needed |
| Real-time | WebSocket  | 8000/ws | ✅ Ready        |

---

## ⚡ 30-Second Setup

### Terminal 1: Frontend

```bash
cd /Users/mahesh/Project/Task-manager/frontend
npm install
npm run dev
```

### Terminal 2: Backend

```bash
cd /Users/mahesh/Project/Task-manager/backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Terminal 3: MongoDB (if local)

```bash
brew services start mongodb-community
```

### Then Visit

- **App**: http://localhost:3000
- **API Docs**: http://localhost:8000/docs

---

## 📂 Key Files & Their Purposes

### Frontend

| File                             | Purpose                       |
| -------------------------------- | ----------------------------- |
| `src/services/apiClient.ts`      | Centralized API communication |
| `src/context/AuthContext.tsx`    | Global authentication state   |
| `src/app/layout.tsx`             | Root layout with AuthProvider |
| `src/app/page.tsx`               | Dashboard/home page           |
| `src/app/projects/page.tsx`      | Projects listing              |
| `src/app/projects/[id]/page.tsx` | Project detail & tasks        |
| `src/components/Button.tsx`      | Reusable button component     |
| `src/types/index.ts`             | TypeScript interfaces         |
| `.env.local`                     | Frontend config               |

### Backend

| File                     | Purpose                    |
| ------------------------ | -------------------------- |
| `app/main.py`            | FastAPI app setup & routes |
| `app/core/config.py`     | Configuration management   |
| `app/core/security.py`   | JWT & password hashing     |
| `app/db/mongodb.py`      | MongoDB connection         |
| `app/models/models.py`   | Data models                |
| `app/schemas/schemas.py` | Pydantic validation        |
| `app/crud/`              | Database operations        |
| `app/api/v1/endpoints/`  | API routes                 |
| `requirements.txt`       | Python dependencies        |
| `.env`                   | Backend config             |

---

## 🔄 Full User Flow

```
1. User visits http://localhost:3000
   ↓
2. Redirected to /register if not authenticated
   ↓
3. Register/Login via FastAPI backend
   ↓
4. JWT token stored in localStorage
   ↓
5. Token sent with every API request (Bearer token)
   ↓
6. Frontend receives response, stores in AuthContext
   ↓
7. User can now:
   - View/create/edit/delete projects
   - View/create/edit/delete tasks
   - Add comments to tasks
   - WebSocket ready for real-time updates
```

---

## 🌐 API Quick Reference

### All requests to `/api/v1/*` require Bearer token in header:

```
Authorization: Bearer YOUR_JWT_TOKEN
```

### Core Endpoints

```
POST   /auth/register          → { email, name, password }
POST   /auth/login             → { email, password }
GET    /auth/me                → Get current user

POST   /projects               → { name, description }
GET    /projects               → List all user projects
GET    /projects/:id           → Get project details
PUT    /projects/:id           → Update project
DELETE /projects/:id           → Delete project

POST   /projects/:id/tasks              → { title, description, priority }
GET    /projects/:id/tasks              → List project tasks
GET    /projects/:id/tasks/:taskId      → Get task details
PUT    /projects/:id/tasks/:taskId      → Update task
DELETE /projects/:id/tasks/:taskId      → Delete task

POST   /projects/:id/tasks/:taskId/comments              → { text }
GET    /projects/:id/tasks/:taskId/comments              → List comments
PUT    /projects/:id/tasks/:taskId/comments/:commentId   → Update comment
DELETE /projects/:id/tasks/:taskId/comments/:commentId   → Delete comment

WS     /ws                              → WebSocket real-time
```

---

## 🗝️ Environment Variables

### Frontend (`.env.local`)

```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
NEXT_PUBLIC_WEBSOCKET_URL=ws://localhost:8000/ws
```

### Backend (`.env`)

```env
MONGODB_URL=mongodb://localhost:27017/task_manager
SECRET_KEY=your-super-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
FRONTEND_URL=http://localhost:3000
DEBUG=True
```

---

## 🧪 Testing Endpoints with cURL

### Register

```bash
curl -X POST "http://localhost:8000/api/v1/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "name": "Test User",
    "password": "securepass123"
  }'
```

### Login

```bash
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "securepass123"
  }'
# Copy the access_token from response
```

### Create Project (use token from login)

```bash
curl -X POST "http://localhost:8000/api/v1/projects" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "My Project",
    "description": "Project description"
  }'
```

---

## 📊 Database Collections

### users

```javascript
// Query example
db.users.findOne({ email: "test@example.com" });

// Created with
{
  email, name, hashed_password, created_at, updated_at;
}
```

### projects

```javascript
// Query example
db.projects.find({ user_id: "user_123" });

// Created with
{
  name, description, user_id, created_at, updated_at;
}
```

### tasks

```javascript
// Query example
db.tasks.find({ project_id: "project_123" });

// Created with
{
  project_id,
    title,
    description,
    status,
    priority,
    assigned_to,
    created_at,
    updated_at;
}
```

### comments

```javascript
// Query example
db.comments.find({ task_id: "task_123" });

// Created with
{
  task_id, user_id, text, created_at, updated_at;
}
```

---

## ✅ Checklist Before Deployment

- [ ] Install MongoDB and verify connection
- [ ] Update `.env` files with production credentials
- [ ] Set `SECRET_KEY` to secure random value
- [ ] Set `DEBUG=False` in backend
- [ ] Update `FRONTEND_URL` to production domain
- [ ] Test full authentication flow
- [ ] Test project CRUD operations
- [ ] Test task CRUD operations
- [ ] Test WebSocket connection
- [ ] Run backend tests: `pytest`
- [ ] Run frontend linting: `npm run lint`
- [ ] Build frontend: `npm run build`
- [ ] Deploy frontend to Vercel
- [ ] Deploy backend to Render/Railway
- [ ] Update frontend env vars to production URLs
- [ ] Test integration after deployment

---

## 🐛 Common Issues & Solutions

| Issue                       | Solution                                               |
| --------------------------- | ------------------------------------------------------ |
| "Cannot connect to backend" | Ensure backend is running, check port 8000             |
| "401 Unauthorized"          | Login again, token may have expired                    |
| "CORS error"                | Check FRONTEND_URL in backend .env                     |
| "MongoDB connection failed" | Check connection string, ensure MongoDB is running     |
| "WebSocket failed"          | Ensure backend is running, check firewall              |
| "Port already in use"       | Kill process or use different port                     |
| "Import errors"             | Run `npm install` or `pip install -r requirements.txt` |

---

## 📚 Documentation Files

| Document            | Purpose                       |
| ------------------- | ----------------------------- |
| `README.md`         | Project overview & tech stack |
| `SETUP.md`          | Frontend quick start guide    |
| `BACKEND_SETUP.md`  | Backend setup & deployment    |
| `FRONTEND_GUIDE.md` | Frontend architecture details |
| This file           | Quick reference & checklists  |

---

## 🎯 Feature Roadmap

### ✅ Phase 1 (Completed)

- User authentication (register/login/logout)
- Project CRUD
- Task CRUD with status/priority
- Protected routes

### 🔄 Phase 2 (Next)

- [ ] Real-time task updates via WebSocket
- [ ] Comments implementation in UI
- [ ] Task status workflow UI
- [ ] User assignment UI

### 🎁 Phase 3 (Future)

- [ ] Project sharing/permissions
- [ ] Team collaboration
- [ ] Notifications
- [ ] File attachments
- [ ] Advanced search

---

## 💡 Pro Tips

1. **Fast Testing**: Use the Swagger UI at `http://localhost:8000/docs` instead of cURL
2. **Debug Frontend**: Check browser DevTools > Network tab for API calls
3. **Debug Backend**: Check terminal output for error logs
4. **Clear Cache**: If issues persist, clear browser cache and localStorage
5. **Check Logs**: Always check both frontend and backend console for errors
6. **Use TypeScript**: Leverage type safety in frontend for fewer bugs
7. **Async Awareness**: Backend is fully async - good for scalability
8. **Real-time Ready**: WebSocket foundation is ready, just needs UI integration

---

## 🚀 Next Commands

**Get started right now:**

```bash
# Terminal 1: Navigate and start frontend
cd /Users/mahesh/Project/Task-manager/frontend && npm run dev

# Terminal 2: Navigate and start backend
cd /Users/mahesh/Project/Task-manager/backend && source venv/bin/activate && uvicorn app.main:app --reload

# Terminal 3: Verify MongoDB is running
brew services list | grep mongodb-community
```

**Then visit:**

- Frontend: http://localhost:3000
- Swagger UI: http://localhost:8000/docs

---

## 📞 Quick Help

- **Frontend Issues?** → Check `SETUP.md` and `FRONTEND_GUIDE.md`
- **Backend Issues?** → Check `BACKEND_SETUP.md`
- **API Questions?** → Visit http://localhost:8000/docs (Swagger UI)
- **General Questions?** → Check `README.md`

---

**You're all set! Happy building! 🎉**

_Last Updated: November 3, 2025_
