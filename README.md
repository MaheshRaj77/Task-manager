# Task Manager - Collaboration Platform

A modern, scalable web application for managing projects and collaborating with teams in real-time. Built with Next.js, FastAPI, MongoDB, and WebSockets.

## 🚀 Quick Start

### Prerequisites

- Node.js 18+ (for frontend)
- Python 3.10+ (for backend)
- MongoDB (local or MongoDB Atlas)

### Clone & Setup

```bash
# Navigate to project root
cd /Users/mahesh/Project/Task-manager

# Frontend Setup
cd frontend
npm install
npm run dev

# Backend Setup (in a new terminal)
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **WebSocket**: ws://localhost:8000/ws

---

## 📁 Project Structure

```
task-manager/
├── frontend/                 # Next.js 14 frontend application
│   ├── src/
│   │   ├── app/             # Pages and layout
│   │   ├── components/      # Reusable React components
│   │   ├── context/         # React Context (Auth)
│   │   ├── hooks/           # Custom React hooks (WebSocket)
│   │   ├── services/        # API client and services
│   │   ├── types/           # TypeScript interfaces
│   │   └── utils/           # Helper functions
│   ├── .env.local          # Frontend environment variables
│   └── FRONTEND_GUIDE.md   # Frontend documentation
│
├── backend/                 # FastAPI backend application
│   ├── app/
│   │   ├── api/v1/         # API endpoints
│   │   ├── core/           # Configuration and security
│   │   ├── crud/           # Database operations
│   │   ├── db/             # MongoDB connection
│   │   ├── models/         # Data models
│   │   ├── schemas/        # Pydantic schemas
│   │   └── main.py         # FastAPI app
│   ├── tests/              # Unit and integration tests
│   ├── requirements.txt    # Python dependencies
│   ├── .env               # Backend environment variables
│   └── BACKEND_SETUP.md   # Backend documentation
│
├── SETUP.md               # Frontend quick start guide
├── BACKEND_SETUP.md       # Backend quick start guide
└── README.md              # This file
```

---

## ✨ Features

### ✅ Completed

- **User Authentication**: Register, login, logout with JWT
- **Project Management**: Create, read, update, delete projects
- **Task Management**: Create, read, update, delete tasks with status/priority
- **Real-time Support**: WebSocket foundation for live updates
- **Protected Routes**: Authentication required for sensitive operations
- **Type-Safe**: Full TypeScript support (frontend) and type hints (backend)
- **Professional UI**: Responsive design with Tailwind CSS
- **API Documentation**: Auto-generated Swagger UI

### 🔄 In Progress

- [ ] Comments on tasks
- [ ] Real-time task updates via WebSocket
- [ ] User assignments on tasks

### 🎯 Planned Features

- [ ] Task notifications
- [ ] Project sharing and permissions
- [ ] File attachments
- [ ] Activity logs
- [ ] Advanced search and filtering

---

## 🛠️ Tech Stack

### Frontend

- **Framework**: Next.js 14 with App Router
- **Language**: TypeScript
- **State Management**: React Context API
- **Styling**: Tailwind CSS
- **HTTP Client**: Fetch API with centralized service
- **Real-time**: Custom WebSocket hook
- **Validation**: Pydantic/Email-validator

### Backend

- **Framework**: FastAPI
- **Language**: Python 3.10+
- **Database**: MongoDB with Motor (async)
- **Authentication**: JWT with Python-jose
- **Security**: Bcrypt password hashing
- **Real-time**: WebSocket with broadcast manager
- **Validation**: Pydantic models
- **Documentation**: Auto-generated Swagger/OpenAPI

### Deployment Ready

- **Frontend**: Vercel, Netlify
- **Backend**: Render, Railway, Heroku
- **Database**: MongoDB Atlas
- **Docker**: Containerized deployment

---

## 📖 Documentation

### Frontend

- Start here: [`SETUP.md`](/SETUP.md)
- Full guide: [`FRONTEND_GUIDE.md`](/frontend/FRONTEND_GUIDE.md)

### Backend

- Start here: [`BACKEND_SETUP.md`](/BACKEND_SETUP.md)
- Full setup: Read the BACKEND_SETUP.md in project root

---

## 🔌 API Endpoints

### Authentication

```
POST   /api/v1/auth/register     # Register new user
POST   /api/v1/auth/login        # Login user
GET    /api/v1/auth/me           # Get current user
```

### Projects

```
POST   /api/v1/projects          # Create project
GET    /api/v1/projects          # List user's projects
GET    /api/v1/projects/:id      # Get project details
PUT    /api/v1/projects/:id      # Update project
DELETE /api/v1/projects/:id      # Delete project
```

### Tasks

```
POST   /api/v1/projects/:id/tasks              # Create task
GET    /api/v1/projects/:id/tasks              # List tasks
GET    /api/v1/projects/:id/tasks/:taskId      # Get task
PUT    /api/v1/projects/:id/tasks/:taskId      # Update task
DELETE /api/v1/projects/:id/tasks/:taskId      # Delete task
```

### Comments

```
POST   /api/v1/projects/:id/tasks/:taskId/comments              # Create comment
GET    /api/v1/projects/:id/tasks/:taskId/comments              # List comments
PUT    /api/v1/projects/:id/tasks/:taskId/comments/:commentId   # Update comment
DELETE /api/v1/projects/:id/tasks/:taskId/comments/:commentId   # Delete comment
```

### WebSocket

```
WS     /ws                        # Real-time updates
```

---

## 🔐 Security Features

- **Password Hashing**: Bcrypt with automatic salt
- **JWT Tokens**: 30-minute expiration (configurable)
- **CORS Protection**: Whitelist-based origin validation
- **Authorization**: User ownership checks on all resources
- **Input Validation**: Pydantic schemas on all endpoints
- **SQL Injection Protection**: MongoDB with parameterized queries
- **HTTPS Ready**: Deploy with SSL/TLS certificates

---

## 🚀 Deployment

### Frontend (Vercel)

```bash
cd frontend
npm run build
vercel deploy --prod
```

### Backend (Render)

1. Push to GitHub
2. Connect repository to Render
3. Set environment variables
4. Deploy

### Docker Compose (Local)

```bash
docker-compose up
```

---

## 📊 Database Schema

### Users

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

### Projects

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

### Tasks

```javascript
{
  _id: ObjectId,
  project_id: string,
  title: string,
  description: string,
  status: "todo" | "in_progress" | "done",
  priority: "low" | "medium" | "high",
  assigned_to: string (optional),
  created_at: datetime,
  updated_at: datetime
}
```

### Comments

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

## 🧪 Testing

### Frontend Tests

```bash
cd frontend
npm run test
npm run test:coverage
```

### Backend Tests

```bash
cd backend
pytest
pytest --cov=app
```

---

## 🐛 Troubleshooting

### Frontend Issues

**"Cannot connect to backend"**

- Ensure backend is running on http://localhost:8000
- Check `.env.local` has correct `NEXT_PUBLIC_API_URL`
- Check browser console for CORS errors

**"401 Unauthorized"**

- Clear localStorage and login again
- Check token expiration (30 minutes default)
- Verify backend is running

### Backend Issues

**"MongoDB connection failed"**

- Check MongoDB Atlas IP whitelist
- Verify connection string in `.env`
- Ensure database exists

**"WebSocket connection failed"**

- Check backend is running
- Browser must support WebSocket
- Check for firewall issues

**"Port 8000 already in use"**

```bash
# Kill process on port 8000
lsof -ti:8000 | xargs kill -9

# Or use different port
uvicorn app.main:app --port 8001
```

---

## 📝 Configuration

### Frontend (.env.local)

```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
NEXT_PUBLIC_WEBSOCKET_URL=ws://localhost:8000/ws
```

### Backend (.env)

```env
MONGODB_URL=mongodb://localhost:27017/task_manager
SECRET_KEY=your-secret-key
FRONTEND_URL=http://localhost:3000
DEBUG=True
```

---

## 🤝 Contributing

1. Create a feature branch: `git checkout -b feature/amazing-feature`
2. Commit changes: `git commit -m 'Add amazing feature'`
3. Push to branch: `git push origin feature/amazing-feature`
4. Open a Pull Request

---

## 📋 Development Workflow

### Frontend Development

```bash
cd frontend
npm run dev
# Hot reload on save enabled
```

### Backend Development

```bash
cd backend
source venv/bin/activate
uvicorn app.main:app --reload
# Auto-reload on file changes
```

### Both Running

- Frontend: http://localhost:3000
- Backend: http://localhost:8000
- API Docs: http://localhost:8000/docs

---

## 📚 Resources

- [Next.js Documentation](https://nextjs.org/docs)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [MongoDB Documentation](https://docs.mongodb.com/)
- [Tailwind CSS Documentation](https://tailwindcss.com/docs)
- [TypeScript Documentation](https://www.typescriptlang.org/docs/)
- [WebSocket API](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket)

---

## 📄 License

MIT License - feel free to use this project for personal or commercial purposes.

---

## 🙋 Support

For issues or questions:

1. Check the troubleshooting sections in `SETUP.md` and `BACKEND_SETUP.md`
2. Review the frontend guide at `/frontend/FRONTEND_GUIDE.md`
3. Check FastAPI docs at `http://localhost:8000/docs`

---

## 🎉 Next Steps

1. **Test Locally**: Start both frontend and backend, test the full flow
2. **Customize**: Update branding, colors, and features
3. **Deploy**: Follow deployment guides for frontend and backend
4. **Monitor**: Set up error tracking and analytics
5. **Enhance**: Add more features from the planned list

---

**Happy coding! Build amazing collaborative experiences with your team. 🚀**

_Last Updated: November 3, 2025_
