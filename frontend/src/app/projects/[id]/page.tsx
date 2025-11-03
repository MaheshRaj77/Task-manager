// Project Detail Page
// Shows project info and allows managing tasks

'use client';

import { useEffect, useState } from 'react';
import { useParams, useRouter } from 'next/navigation';
import { projectApi, taskApi } from 'viper/services/apiClient';
import ProtectedRoute from 'viper/components/ProtectedRoute';
import Navbar from 'viper/components/Navbar';
import Button from 'viper/components/Button';
import TaskCard from 'viper/components/TaskCard';
import { Task } from 'viper/types';

interface Project {
  id: string;
  name: string;
  description: string;
}

export default function ProjectDetailPage() {
  const params = useParams();
  const router = useRouter();
  const projectId = params.id as string;

  const [project, setProject] = useState<Project | null>(null);
  const [tasks, setTasks] = useState<Task[]>([]);
  const [isLoadingProject, setIsLoadingProject] = useState(true);
  const [isLoadingTasks, setIsLoadingTasks] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [showTaskForm, setShowTaskForm] = useState(false);
  const [taskTitle, setTaskTitle] = useState('');
  const [taskDescription, setTaskDescription] = useState('');
  const [taskPriority, setTaskPriority] = useState('medium');
  const [isCreatingTask, setIsCreatingTask] = useState(false);

  // Fetch project and tasks on mount
  useEffect(() => {
    const fetchProjectAndTasks = async () => {
      setIsLoadingProject(true);
      setIsLoadingTasks(true);
      setError(null);

      const projectResponse = await projectApi.getProject(projectId);
      if (projectResponse.success && projectResponse.data) {
        setProject(projectResponse.data as Project);
      } else {
        setError(projectResponse.error || 'Failed to load project');
      }
      setIsLoadingProject(false);

      const tasksResponse = await taskApi.getProjectTasks(projectId);
      if (tasksResponse.success && tasksResponse.data) {
        setTasks(tasksResponse.data as Task[]);
      } else {
        setError(tasksResponse.error || 'Failed to load tasks');
      }
      setIsLoadingTasks(false);
    };

    fetchProjectAndTasks();
  }, [projectId]);

  const handleCreateTask = async (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    setIsCreatingTask(true);
    setError(null);

    const response = await taskApi.createTask(projectId, taskTitle, taskDescription, 'todo', taskPriority);
    if (response.success && response.data) {
      setTasks([...tasks, response.data as Task]);
      setTaskTitle('');
      setTaskDescription('');
      setTaskPriority('medium');
      setShowTaskForm(false);
    } else {
      setError(response.error || 'Failed to create task');
    }
    setIsCreatingTask(false);
  };

  const handleDeleteTask = async (taskId: string) => {
    if (!globalThis.confirm('Are you sure you want to delete this task?')) {
      return;
    }

    const response = await taskApi.deleteTask(projectId, taskId);
    if (response.success) {
      setTasks(tasks.filter((t) => t.id !== taskId));
    } else {
      setError(response.error || 'Failed to delete task');
    }
  };

  const handleEditTask = (task: Task) => {
    // This would typically open an edit modal or navigate to edit page
    console.log('Edit task:', task);
  };

  return (
    <ProtectedRoute>
      <div className="min-h-screen bg-gray-100">
        <Navbar title={project?.name || 'Project'} />

        <main className="max-w-6xl mx-auto px-4 py-8">
          {error && (
            <div className="mb-6 p-4 bg-red-100 border border-red-400 text-red-700 rounded">
              {error}
            </div>
          )}

          {isLoadingProject && (
            <div className="flex items-center justify-center py-12">
              <div className="animate-spin">
                <div className="w-8 h-8 border-4 border-blue-600 border-t-transparent rounded-full" />
              </div>
            </div>
          )}

          {!isLoadingProject && !project && (
            <div className="text-center py-12">
              <p className="text-gray-600">Project not found</p>
              <Button variant="primary" onClick={() => router.push('/projects')} className="mt-4">
                Back to Projects
              </Button>
            </div>
          )}

          {!isLoadingProject && project && (
            <>
              {/* Project Info */}
              <div className="bg-white rounded-lg shadow-md p-6 mb-8">
                <div className="flex justify-between items-start mb-4">
                  <div>
                    <h1 className="text-3xl font-bold text-gray-900 mb-2">{project.name}</h1>
                    <p className="text-gray-600">{project.description}</p>
                  </div>
                  <Button
                    variant="secondary"
                    onClick={() => router.push('/projects')}
                  >
                    Back to Projects
                  </Button>
                </div>
              </div>

              {/* Tasks Section */}
              <div className="mb-8">
                <div className="flex justify-between items-center mb-6">
                  <h2 className="text-2xl font-bold text-gray-900">Tasks</h2>
                  {!showTaskForm && (
                    <Button variant="primary" onClick={() => setShowTaskForm(true)}>
                      + New Task
                    </Button>
                  )}
                </div>

                {/* Create Task Form */}
                {showTaskForm && (
                  <div className="bg-white rounded-lg shadow-md p-6 mb-8">
                    <h3 className="text-xl font-semibold mb-4">Create New Task</h3>
                    <form onSubmit={handleCreateTask} className="space-y-4">
                      <div>
                        <label htmlFor="taskTitle" className="block text-sm font-medium text-gray-700">
                          Task Title
                        </label>
                        <input
                          id="taskTitle"
                          type="text"
                          value={taskTitle}
                          onChange={(e) => setTaskTitle(e.target.value)}
                          className="mt-1 block w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
                          placeholder="Task title"
                          required
                          disabled={isCreatingTask}
                        />
                      </div>

                      <div>
                        <label htmlFor="taskDescription" className="block text-sm font-medium text-gray-700">
                          Description
                        </label>
                        <textarea
                          id="taskDescription"
                          value={taskDescription}
                          onChange={(e) => setTaskDescription(e.target.value)}
                          className="mt-1 block w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
                          placeholder="Task description"
                          rows={3}
                          disabled={isCreatingTask}
                        />
                      </div>

                      <div>
                        <label htmlFor="taskPriority" className="block text-sm font-medium text-gray-700">
                          Priority
                        </label>
                        <select
                          id="taskPriority"
                          value={taskPriority}
                          onChange={(e) => setTaskPriority(e.target.value)}
                          className="mt-1 block w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
                          disabled={isCreatingTask}
                        >
                          <option value="low">Low</option>
                          <option value="medium">Medium</option>
                          <option value="high">High</option>
                        </select>
                      </div>

                      <div className="flex gap-4">
                        <Button variant="primary" isLoading={isCreatingTask}>
                          Create Task
                        </Button>
                        <Button
                          variant="secondary"
                          onClick={() => setShowTaskForm(false)}
                          type="button"
                        >
                          Cancel
                        </Button>
                      </div>
                    </form>
                  </div>
                )}

                {/* Tasks List */}
                {isLoadingTasks && (
                  <div className="flex items-center justify-center py-12">
                    <div className="animate-spin">
                      <div className="w-8 h-8 border-4 border-blue-600 border-t-transparent rounded-full" />
                    </div>
                  </div>
                )}

                {!isLoadingTasks && tasks.length === 0 && (
                  <div className="text-center py-12 bg-white rounded-lg">
                    <p className="text-gray-600">No tasks yet. Create your first task!</p>
                  </div>
                )}

                {!isLoadingTasks && tasks.length > 0 && (
                  <div className="grid gap-4 grid-cols-1 md:grid-cols-2 lg:grid-cols-3">
                    {tasks.map((task) => (
                      <TaskCard
                        key={task.id}
                        task={task}
                        onEdit={handleEditTask}
                        onDelete={handleDeleteTask}
                      />
                    ))}
                  </div>
                )}
              </div>
            </>
          )}
        </main>
      </div>
    </ProtectedRoute>
  );
}
