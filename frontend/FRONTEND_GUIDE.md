# Task Management & Collaboration Platform - Frontend

A modern, scalable Next.js frontend for managing projects and tasks with real-time collaboration features.

## 🏗️ Project Structure

```
frontend/
├── public/                      # Static assets (images, icons, favicon)
├── src/
│   ├── app/                     # Next.js app directory (pages & layout)
│   │   ├── layout.tsx          # Root layout with AuthProvider
│   │   ├── page.tsx            # Dashboard/home page
│   │   ├── login/page.tsx      # Login page
│   │   ├── register/page.tsx   # Registration page
│   │   ├── projects/
│   │   │   ├── page.tsx        # Projects list page
│   │   │   └── [id]/page.tsx   # Project detail page with tasks
│   │   └── globals.css         # Global styles
│   ├── components/              # Reusable React components
│   │   ├── Navbar.tsx          # Navigation header
│   │   ├── Button.tsx          # Reusable button component
│   │   ├── Card.tsx            # Card container component
│   │   ├── ProtectedRoute.tsx  # Route protection wrapper
│   │   └── TaskCard.tsx        # Individual task display card
│   ├── context/                 # React Context providers
│   │   └── AuthContext.tsx     # Authentication state management
│   ├── hooks/                   # Custom React hooks
│   │   └── useWebSocket.ts     # WebSocket connection hook
│   ├── services/                # API client and backend communication
│   │   └── apiClient.ts        # Centralized API client with token injection
│   ├── types/                   # TypeScript type definitions
│   │   └── index.ts            # Shared types and interfaces
│   ├── utils/                   # Utility functions
│   │   └── index.ts            # Helper functions (formatting, validation, etc.)
│   └── styles/                  # Additional style files
├── .env.local                   # Environment variables (local)
├── next.config.ts              # Next.js configuration
├── tsconfig.json               # TypeScript configuration
├── package.json                # Dependencies and scripts
└── README.md                   # This file
```

## 🚀 Getting Started

### Prerequisites

- Node.js 18+ and npm/yarn
- Backend API running at `http://localhost:8000`

### Installation

1. **Install dependencies:**

   ```bash
   npm install
   ```

2. **Set up environment variables:**
   Create `.env.local` in the root directory:

   ```env
   NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
   NEXT_PUBLIC_WEBSOCKET_URL=ws://localhost:8000/ws
   ```

3. **Run the development server:**

   ```bash
   npm run dev
   ```

   Open [http://localhost:3000](http://localhost:3000) to view it in your browser.

## 📁 Directory Breakdown

### `/src/app`

Next.js App Router pages and layouts. Each folder with `page.tsx` represents a route.

- `page.tsx`: Dashboard (protected, shows after login)
- `login/page.tsx`: User authentication
- `register/page.tsx`: User registration
- `projects/page.tsx`: Project list
- `projects/[id]/page.tsx`: Individual project with tasks

### `/src/components`

Reusable React components for consistent UI:

- **Button.tsx**: Variants (primary, secondary, danger, success), sizes, loading state
- **Card.tsx**: Flexible card container with optional interactive behavior
- **Navbar.tsx**: Common header for authenticated pages
- **ProtectedRoute.tsx**: Wrapper for routes that require authentication
- **TaskCard.tsx**: Displays individual task with status and priority badges

### `/src/context/AuthContext.tsx`

Global authentication state management:

- User information
- Login/Register/Logout functions
- Authentication status
- Error handling
- Token management (localStorage)

Usage:

```tsx
const { user, isAuthenticated, login, logout } = useAuth();
```

### `/src/hooks/useWebSocket.ts`

Custom hook for WebSocket connections:

- Auto-connection on mount
- Automatic reconnection with exponential backoff
- Message handling
- Graceful disconnection

Usage:

```tsx
const { isConnected, data, send } = useWebSocket("/task-updates");
```

### `/src/services/apiClient.ts`

Centralized API client with:

- Automatic token injection for authenticated requests
- Error handling and 401 redirect
- Organized endpoint groups (auth, projects, tasks, comments)
- Request/response typing

Endpoints include:

- **Auth**: `register`, `login`, `logout`, `getCurrentUser`
- **Projects**: `getProjects`, `getProject`, `createProject`, `updateProject`, `deleteProject`
- **Tasks**: `getProjectTasks`, `getTask`, `createTask`, `updateTask`, `deleteTask`
- **Comments**: `getTaskComments`, `addComment`, `deleteComment`

### `/src/types/index.ts`

TypeScript interfaces for type safety:

- `User`: User information
- `Project`: Project details
- `Task`: Task with status and priority
- `Comment`: Task comments
- `ApiResponse<T>`: Generic API response wrapper

### `/src/utils/index.ts`

Helper functions:

- `formatDate()`, `formatDateTime()`: Date formatting
- `validateEmail()`, `validatePassword()`: Input validation
- `truncateText()`: Text truncation
- `getStatusColor()`, `getPriorityColor()`: Badge styling
- `getStatusLabel()`, `getPriorityLabel()`: Label generation
- `getDaysRemaining()`: Deadline calculations

## 🔐 Authentication Flow

1. **Registration/Login**: User provides credentials
2. **Token Storage**: JWT token stored in localStorage
3. **Protected Routes**: Routes wrapped with `ProtectedRoute` component
4. **Token Injection**: `apiClient` automatically adds token to requests
5. **Auto-redirect**: 401 responses redirect to login
6. **AuthProvider**: Root layout wrapped with `AuthProvider` for global state

## 🎨 Styling

The app uses **Tailwind CSS** for styling:

- Consistent spacing and colors via Tailwind utilities
- Responsive design (mobile-first)
- Dark mode ready (classes available)
- Custom component variants in Button, Card, etc.

Global styles in `src/app/globals.css`.

## 🔗 Key Features

### ✅ User Authentication

- Registration with validation
- Secure login with JWT tokens
- Persistent sessions (localStorage)
- Auto logout on 401 response

### 📋 Project Management

- Create, read, update, delete projects
- List all user's projects
- Navigate to project details

### ✅ Task Management

- Create tasks within projects
- Set priority (low, medium, high) and status (todo, in_progress, done)
- View tasks per project
- Delete tasks
- (Future) Edit and update task status

### 💬 Collaboration (Ready)

- Comment endpoints available in API client
- WebSocket hook for real-time updates
- Ready for implementation

## 🚦 Development Flow

1. **Start dev server**: `npm run dev`
2. **Register**: Navigate to `/register` and create account
3. **Login**: Authenticate at `/login`
4. **Manage Projects**: Create, view, and delete projects at `/projects`
5. **Manage Tasks**: Click "View Tasks" to manage tasks in a project
6. **Real-time**: WebSocket hook ready for real-time task updates

## 🧪 Testing

Run linting and type checking:

```bash
# Run ESLint
npm run lint

# Check TypeScript
npx tsc --noEmit
```

## 📦 Build & Deploy

### Production Build

```bash
npm run build
npm run start
```

### Deploy to Vercel

1. Push to GitHub
2. Connect repository to Vercel
3. Set environment variables in Vercel dashboard:
   - `NEXT_PUBLIC_API_URL`: Backend API URL
   - `NEXT_PUBLIC_WEBSOCKET_URL`: WebSocket URL
4. Deploy automatically

## 🔄 Integration with Backend

Ensure backend is running and accessible:

```bash
# Backend default address
http://localhost:8000/api/v1
```

Update `.env.local` if backend is hosted elsewhere:

```env
NEXT_PUBLIC_API_URL=https://your-backend.com/api/v1
NEXT_PUBLIC_WEBSOCKET_URL=wss://your-backend.com/ws
```

## 📝 Environment Variables

| Variable                    | Description          | Example                        |
| --------------------------- | -------------------- | ------------------------------ |
| `NEXT_PUBLIC_API_URL`       | Backend API base URL | `http://localhost:8000/api/v1` |
| `NEXT_PUBLIC_WEBSOCKET_URL` | WebSocket server URL | `ws://localhost:8000/ws`       |

## 🤝 Contributing

1. Create a feature branch
2. Make changes
3. Run linting: `npm run lint`
4. Commit and push
5. Create a pull request

## 📄 License

MIT - See LICENSE file

## 📞 Support

For issues, questions, or feedback, create an issue in the repository.

---

**Happy coding!** 🚀
