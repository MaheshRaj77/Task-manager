// TaskCard Component
// Displays individual task with status and priority

'use client';

import { Task } from 'viper/types';
import { getStatusColor, getPriorityColor, getStatusLabel, getPriorityLabel } from 'viper/utils';
import Button from 'viper/components/Button';

interface TaskCardProps {
  readonly task: Task;
  readonly onEdit: (task: Task) => void;
  readonly onDelete: (taskId: string) => void;
}

export function TaskCard({ task, onEdit, onDelete }: TaskCardProps) {
  return (
    <div className="bg-white rounded-lg shadow-md p-4 hover:shadow-lg transition-shadow">
      <div className="flex items-start justify-between mb-3">
        <h3 className="text-lg font-semibold text-gray-900 flex-1 pr-4">{task.title}</h3>
        <span className={`inline-block px-2 py-1 text-xs font-semibold rounded-full ${getStatusColor(task.status)}`}>
          {getStatusLabel(task.status)}
        </span>
      </div>

      <p className="text-gray-600 text-sm mb-3">{task.description}</p>

      <div className="flex items-center justify-between mb-4">
        <span className={`inline-block px-2 py-1 text-xs font-semibold rounded-full ${getPriorityColor(task.priority)}`}>
          {getPriorityLabel(task.priority)}
        </span>
      </div>

      <div className="flex gap-2">
        <Button variant="primary" size="sm" onClick={() => onEdit(task)}>
          Edit
        </Button>
        <Button variant="danger" size="sm" onClick={() => onDelete(task.id)}>
          Delete
        </Button>
      </div>
    </div>
  );
}

export default TaskCard;
