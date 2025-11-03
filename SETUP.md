# Task Manager Frontend - Complete Setup Guide

## ✅ What Has Been Completed

### 1. **Project Structure**

All recommended directories have been created:

- ✅ `/src/app` - Pages and layout
- ✅ `/src/components` - Reusable components (Button, Card, Navbar, TaskCard, ProtectedRoute)
- ✅ `/src/context` - AuthContext for global state
- ✅ `/src/hooks` - Custom useWebSocket hook
- ✅ `/src/services` - Centralized apiClient with all endpoints
- ✅ `/src/types` - TypeScript interfaces
- ✅ `/src/utils` - Helper functions
- ✅ `/src/styles` - CSS directory

### 2. **Core Pages Created**

- ✅ `/` (Dashboard) - Home page with quick actions
- ✅ `/login` - User login form
- ✅ `/register` - User registration form
- ✅ `/projects` - Projects list page
- ✅ `/projects/[id]` - Project detail with task management

### 3. **Authentication System**

- ✅ AuthContext with login/register/logout
- ✅ JWT token storage (localStorage)
- ✅ Protected routes wrapper
- ✅ Auto-redirect on 401
- ✅ User state persistence

### 4. **API Client**

- ✅ Centralized request handler with error handling
- ✅ Automatic token injection for authenticated requests
- ✅ All endpoints organized (auth, projects, tasks, comments)
- ✅ TypeScript support with generic responses

### 5. **Reusable Components**

- ✅ Button (variants: primary, secondary, danger, success)
- ✅ Card (flexible container with optional interactive mode)
- ✅ Navbar (header with user welcome and logout)
- ✅ ProtectedRoute (authentication wrapper)
- ✅ TaskCard (individual task display)

### 6. **Utilities & Types**

- ✅ Date formatting functions
- ✅ Validation helpers (email, password)
- ✅ Badge color generators
- ✅ Status and priority label helpers
- ✅ All TypeScript interfaces defined

### 7. **Configuration**

- ✅ `.env.local` with API and WebSocket URLs
- ✅ AuthProvider wrapped in root layout
- ✅ Metadata updated
- ✅ TypeScript path alias: `viper/*`

---

## 🚀 How to Get Started

### Step 1: Verify Environment Setup

```bash
cd /Users/mahesh/Project/Task-manager/frontend
npm install
```

### Step 2: Configure Environment Variables

Check `.env.local`:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
NEXT_PUBLIC_WEBSOCKET_URL=ws://localhost:8000/ws
```

Update if your backend is at a different location.

### Step 3: Start Frontend Development Server

```bash
npm run dev
```

Access the app at: `http://localhost:3000`

### Step 4: Ensure Backend is Running

```bash
# In a separate terminal, from your backend directory
uvicorn app.main:app --reload
```

Backend should be accessible at: `http://localhost:8000`

---

## 📖 Using the Application

### 1. **Register a New Account**

- Go to `http://localhost:3000/register`
- Fill in: Name, Email, Password
- Password must be at least 8 characters
- Click "Register"

### 2. **Login**

- Go to `http://localhost:3000/login`
- Use your registered email and password
- You'll be redirected to the dashboard

### 3. **Create a Project**

- Click "Go to Projects" or navigate to `/projects`
- Click "+ New Project"
- Fill in project name and description
- Click "Create Project"

### 4. **Manage Tasks**

- From projects list, click "View Tasks"
- Click "+ New Task"
- Fill in: Title, Description, Priority (Low/Medium/High)
- Tasks are created in "todo" status by default
- Edit/Delete tasks (edit will be available after backend updates)

### 5. **Logout**

- Click "Logout" button in navbar

---

## 🔗 Frontend File Structure Map

### Pages (Routes)

```
app/
├── page.tsx                 → / (Dashboard)
├── login/page.tsx          → /login
├── register/page.tsx       → /register
└── projects/
    ├── page.tsx            → /projects (list)
    └── [id]/page.tsx       → /projects/:id (detail)
```

### Shared Components

```
components/
├── Button.tsx              → Reusable button with variants
├── Card.tsx                → Container component
├── Navbar.tsx              → Page header
├── ProtectedRoute.tsx      → Auth wrapper
└── TaskCard.tsx            → Task display
```

### State & Logic

```
context/
└── AuthContext.tsx         → Global auth state + useAuth hook

hooks/
└── useWebSocket.ts         → WebSocket for real-time updates

services/
└── apiClient.ts            → API calls + token management

utils/
└── index.ts                → Helper functions

types/
└── index.ts                → TypeScript interfaces
```

---

## 🔄 API Integration

The frontend is fully configured to communicate with your FastAPI backend.

### Key Endpoints Called:

**Auth**

- `POST /auth/register` - Create account
- `POST /auth/login` - Authenticate
- `GET /auth/me` - Get current user

**Projects**

- `GET /projects` - List user's projects
- `GET /projects/:id` - Get project detail
- `POST /projects` - Create project
- `PUT /projects/:id` - Update project
- `DELETE /projects/:id` - Delete project

**Tasks**

- `GET /projects/:id/tasks` - List project tasks
- `POST /projects/:id/tasks` - Create task
- `PUT /projects/:id/tasks/:taskId` - Update task
- `DELETE /projects/:id/tasks/:taskId` - Delete task

**Comments** (Ready for implementation)

- `GET /projects/:id/tasks/:taskId/comments`
- `POST /projects/:id/tasks/:taskId/comments`
- `DELETE /projects/:id/tasks/:taskId/comments/:commentId`

---

## 🎯 Next Steps (Feature Implementation)

### Phase 1: Core Features (Done ✅)

- ✅ User authentication (register/login/logout)
- ✅ Project CRUD
- ✅ Task CRUD
- ✅ Protected routes

### Phase 2: Enhancements (Ready for Implementation)

- [ ] Task status updates (change from todo → in_progress → done)
- [ ] Task editing
- [ ] Comments on tasks
- [ ] User assignments on tasks
- [ ] Real-time updates via WebSocket

### Phase 3: Polish

- [ ] Form validation enhancements
- [ ] Loading states
- [ ] Error notifications
- [ ] Success messages
- [ ] Pagination for large projects
- [ ] Search/filter tasks

### Phase 4: Advanced Features

- [ ] Project sharing/permissions
- [ ] Team collaboration
- [ ] Task notifications
- [ ] Activity logs
- [ ] File attachments

---

## 🐛 Troubleshooting

### Issue: "Cannot find module viper/\*"

**Solution**: Path alias uses `viper/*` instead of `@/`. Check `tsconfig.json`:

```json
{
  "paths": {
    "viper/*": ["./src/*"]
  }
}
```

### Issue: 401 Unauthorized on API calls

**Solution**:

- Ensure backend is running
- Check token is stored: `localStorage.getItem('authToken')`
- Verify `.env.local` has correct API URL

### Issue: WebSocket connection fails

**Solution**:

- Check backend WebSocket endpoint is running
- Verify `NEXT_PUBLIC_WEBSOCKET_URL` is correct
- Try disabling auto-connect: `useWebSocket(url, { autoConnect: false })`

### Issue: "Backend not responding"

**Solution**:

```bash
# Test backend connectivity
curl http://localhost:8000/api/v1/health

# If not responding, restart backend:
uvicorn app.main:app --reload
```

---

## 📚 Key Concepts

### AuthProvider & useAuth

The root layout wraps your app with `AuthProvider`, making `useAuth()` available everywhere:

```tsx
const { user, isAuthenticated, login, logout } = useAuth();
```

### ProtectedRoute

Wraps components that require authentication:

```tsx
<ProtectedRoute>
  <YourComponent />
</ProtectedRoute>
```

### API Client

All API calls go through centralized `apiClient`:

```tsx
const {
  authApi,
  projectApi,
  taskApi,
  commentApi,
} = require("viper/services/apiClient");

// Each returns: { success: boolean, data?: T, error?: string }
const response = await projectApi.getProjects();
```

### TypeScript Support

Full type safety with interfaces:

```tsx
import { User, Project, Task, Comment } from "viper/types";
```

---

## ⚙️ Development Commands

```bash
# Start development server
npm run dev

# Build for production
npm run build

# Start production server
npm start

# Run linting
npm run lint

# Check TypeScript
npx tsc --noEmit

# View build analysis
npm run build -- --analyze
```

---

## 📝 Project Tree

```
frontend/
├── .env.local                 # Environment variables
├── .eslintrc.json            # Linting config
├── next.config.ts            # Next.js config
├── tsconfig.json             # TypeScript config
├── package.json              # Dependencies
├── FRONTEND_GUIDE.md         # Full documentation
├── SETUP.md                  # This file
├── public/                   # Static assets
└── src/
    ├── app/                  # Pages & layout
    │   ├── layout.tsx
    │   ├── page.tsx
    │   ├── globals.css
    │   ├── login/page.tsx
    │   ├── register/page.tsx
    │   └── projects/
    │       ├── page.tsx
    │       └── [id]/page.tsx
    ├── components/           # Reusable components
    │   ├── Button.tsx
    │   ├── Card.tsx
    │   ├── Navbar.tsx
    │   ├── TaskCard.tsx
    │   └── ProtectedRoute.tsx
    ├── context/              # State management
    │   └── AuthContext.tsx
    ├── hooks/                # Custom hooks
    │   └── useWebSocket.ts
    ├── services/             # API client
    │   └── apiClient.ts
    ├── types/                # TypeScript types
    │   └── index.ts
    ├── utils/                # Helper functions
    │   └── index.ts
    └── styles/               # CSS files
        └── (additional styles)
```

---

## 🎉 You're All Set!

Your frontend is fully structured and ready for development. All core features are in place and the API integration is configured.

### Quick Start Recap:

1. ✅ Environment setup: `npm install`
2. ✅ Start dev server: `npm run dev`
3. ✅ Visit: `http://localhost:3000`
4. ✅ Register/Login to test
5. ✅ Create projects and manage tasks

### Support:

- Check `FRONTEND_GUIDE.md` for detailed documentation
- Review component files for usage examples
- API client has inline documentation for all endpoints

**Happy coding! 🚀**

---

_Last Updated: November 3, 2025_
