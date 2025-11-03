// Card Component
// Reusable card container for consistent styling

'use client';

import { ReactNode } from 'react';

interface CardProps {
  readonly children: ReactNode;
  readonly title?: string;
  readonly description?: string;
  readonly className?: string;
  readonly onClick?: () => void;
  readonly interactive?: boolean;
}

export function Card({
  children,
  title,
  description,
  className = '',
  onClick,
  interactive = false,
}: CardProps) {
  const interactiveStyles = interactive ? 'cursor-pointer hover:shadow-lg transition-shadow' : '';

  if (interactive && onClick) {
    return (
      <button
        onClick={onClick}
        className={`text-left bg-white rounded-lg shadow-md p-6 ${interactiveStyles} ${className}`}
      >
        {title && <h3 className="text-lg font-semibold text-gray-900 mb-2">{title}</h3>}
        {description && <p className="text-gray-600 text-sm mb-4">{description}</p>}
        {children}
      </button>
    );
  }

  return (
    <div className={`bg-white rounded-lg shadow-md p-6 ${className}`}>
      {title && <h3 className="text-lg font-semibold text-gray-900 mb-2">{title}</h3>}
      {description && <p className="text-gray-600 text-sm mb-4">{description}</p>}
      {children}
    </div>
  );
}

export default Card;
