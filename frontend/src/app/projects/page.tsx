// Projects Page Component
// Displays list of projects and allows creating new ones

'use client';

import { useEffect, useState } from 'react';
import { projectApi } from 'viper/services/apiClient';
import ProtectedRoute from 'viper/components/ProtectedRoute';
import Navbar from 'viper/components/Navbar';
import Button from 'viper/components/Button';
import Card from 'viper/components/Card';
import Link from 'next/link';

interface Project {
  id: string;
  name: string;
  description: string;
  createdAt: string;
}

export default function ProjectsPage() {
  const [projects, setProjects] = useState<Project[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [showForm, setShowForm] = useState(false);
  const [projectName, setProjectName] = useState('');
  const [projectDescription, setProjectDescription] = useState('');
  const [isCreating, setIsCreating] = useState(false);

  // Fetch projects on mount
  useEffect(() => {
    const fetchProjects = async () => {
      setIsLoading(true);
      setError(null);
      const response = await projectApi.getProjects();
      if (response.success && response.data) {
        setProjects(response.data as Project[]);
      } else {
        setError(response.error || 'Failed to load projects');
      }
      setIsLoading(false);
    };

    fetchProjects();
  }, []);

  const handleCreateProject = async (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    setIsCreating(true);
    setError(null);

    const response = await projectApi.createProject(projectName, projectDescription);
    if (response.success && response.data) {
      setProjects([...projects, response.data as Project]);
      setProjectName('');
      setProjectDescription('');
      setShowForm(false);
    } else {
      setError(response.error || 'Failed to create project');
    }
    setIsCreating(false);
  };

  const handleDeleteProject = async (projectId: string) => {
    if (!globalThis.confirm('Are you sure you want to delete this project?')) {
      return;
    }

    const response = await projectApi.deleteProject(projectId);
    if (response.success) {
      setProjects(projects.filter((p) => p.id !== projectId));
    } else {
      setError(response.error || 'Failed to delete project');
    }
  };

  return (
    <ProtectedRoute>
      <div className="min-h-screen bg-gray-100">
        <Navbar title="Projects" />

        {/* Main Content */}
        <main className="max-w-6xl mx-auto px-4 py-8">
          {error && (
            <div className="mb-6 p-4 bg-red-100 border border-red-400 text-red-700 rounded">
              {error}
            </div>
          )}

          {/* Create Project Form */}
          {showForm ? (
            <Card className="mb-8">
              <h2 className="text-xl font-semibold mb-4">Create New Project</h2>
              <form onSubmit={handleCreateProject} className="space-y-4">
                <div>
                  <label htmlFor="projectName" className="block text-sm font-medium text-gray-700">
                    Project Name
                  </label>
                  <input
                    id="projectName"
                    type="text"
                    value={projectName}
                    onChange={(e) => setProjectName(e.target.value)}
                    className="mt-1 block w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
                    placeholder="My Project"
                    required
                    disabled={isCreating}
                  />
                </div>

                <div>
                  <label htmlFor="projectDescription" className="block text-sm font-medium text-gray-700">
                    Description
                  </label>
                  <textarea
                    id="projectDescription"
                    value={projectDescription}
                    onChange={(e) => setProjectDescription(e.target.value)}
                    className="mt-1 block w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
                    placeholder="Project description"
                    rows={4}
                    disabled={isCreating}
                  />
                </div>

                <div className="flex gap-4">
                  <Button variant="primary" isLoading={isCreating}>
                    Create Project
                  </Button>
                  <Button
                    variant="secondary"
                    onClick={() => setShowForm(false)}
                    type="button"
                  >
                    Cancel
                  </Button>
                </div>
              </form>
            </Card>
          ) : (
            <Button className="mb-8" onClick={() => setShowForm(true)}>
              + New Project
            </Button>
          )}

          {/* Projects List */}
          {isLoading && (
            <div className="flex items-center justify-center py-12">
              <div className="animate-spin">
                <div className="w-8 h-8 border-4 border-blue-600 border-t-transparent rounded-full" />
              </div>
            </div>
          )}
          {!isLoading && projects.length === 0 && (
            <div className="text-center py-12">
              <p className="text-gray-600 mb-4">No projects yet. Create your first project!</p>
            </div>
          )}
          {!isLoading && projects.length > 0 && (
            <div className="grid gap-6 grid-cols-1 md:grid-cols-2 lg:grid-cols-3">
              {projects.map((project) => (
                <Card key={project.id} title={project.name} description={project.description}>
                  <div className="flex gap-3 mt-4">
                    <Link
                      href={`/projects/${project.id}`}
                      className="flex-1 px-3 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-md text-sm font-medium text-center transition-colors"
                    >
                      View Tasks
                    </Link>
                    <Button
                      variant="danger"
                      size="sm"
                      onClick={() => handleDeleteProject(project.id)}
                    >
                      Delete
                    </Button>
                  </div>
                </Card>
              ))}
            </div>
          )}
        </main>
      </div>
    </ProtectedRoute>
  );
}
