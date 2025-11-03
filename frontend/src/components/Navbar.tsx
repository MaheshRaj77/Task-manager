// Navbar Component
// Common header for authenticated pages

'use client';

import { useAuth } from 'viper/context/AuthContext';
import Link from 'next/link';

interface NavbarProps {
  readonly title?: string;
}

export function Navbar({ title = 'Task Manager' }: NavbarProps) {
  const { user, logout } = useAuth();

  return (
    <header className="bg-white shadow">
      <div className="max-w-6xl mx-auto px-4 py-6 flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold text-gray-900">{title}</h1>
          {user && <p className="text-sm text-gray-600 mt-1">Welcome, {user.name}</p>}
        </div>
        <div className="flex items-center gap-4">
          <Link href="/projects" className="text-gray-600 hover:text-gray-900 font-medium">
            Projects
          </Link>
          <button
            onClick={logout}
            className="px-4 py-2 bg-red-600 hover:bg-red-700 text-white rounded-md text-sm font-medium transition-colors"
          >
            Logout
          </button>
        </div>
      </div>
    </header>
  );
}

export default Navbar;
