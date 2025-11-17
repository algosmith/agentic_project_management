/**
 * Project state management using Zustand
 * 
 * Manages global state for projects, tasks, and related data
 */

import { create } from 'zustand';
import { devtools, persist } from 'zustand/middleware';

interface Project {
  id: string;
  name: string;
  code: string;
  status: string;
  startDate?: Date;
  finishDate?: Date;
  budget?: number;
}

interface Task {
  id: string;
  projectId: string;
  name: string;
  startDate?: Date;
  endDate?: Date;
  progress: number;
  isCritical: boolean;
}

interface ProjectState {
  // State
  projects: Project[];
  currentProject: Project | null;
  tasks: Task[];
  isLoading: boolean;
  error: string | null;

  // Actions
  setProjects: (projects: Project[]) => void;
  setCurrentProject: (project: Project | null) => void;
  addProject: (project: Project) => void;
  updateProject: (projectId: string, updates: Partial<Project>) => void;
  deleteProject: (projectId: string) => void;
  setTasks: (tasks: Task[]) => void;
  addTask: (task: Task) => void;
  updateTask: (taskId: string, updates: Partial<Task>) => void;
  deleteTask: (taskId: string) => void;
  setLoading: (isLoading: boolean) => void;
  setError: (error: string | null) => void;
  clearError: () => void;
}

/**
 * Project store for global project state management
 * 
 * Features:
 * - Project CRUD operations
 * - Task management
 * - Loading and error states
 * - Persistence to localStorage
 * - DevTools integration
 */
export const useProjectStore = create<ProjectState>()(
  devtools(
    persist(
      (set) => ({
        // Initial state
        projects: [],
        currentProject: null,
        tasks: [],
        isLoading: false,
        error: null,

        // Actions
        setProjects: (projects) => set({ projects }),

        setCurrentProject: (project) => set({ currentProject: project }),

        addProject: (project) =>
          set((state) => ({
            projects: [...state.projects, project],
          })),

        updateProject: (projectId, updates) =>
          set((state) => ({
            projects: state.projects.map((p) =>
              p.id === projectId ? { ...p, ...updates } : p
            ),
            currentProject:
              state.currentProject?.id === projectId
                ? { ...state.currentProject, ...updates }
                : state.currentProject,
          })),

        deleteProject: (projectId) =>
          set((state) => ({
            projects: state.projects.filter((p) => p.id !== projectId),
            currentProject:
              state.currentProject?.id === projectId ? null : state.currentProject,
          })),

        setTasks: (tasks) => set({ tasks }),

        addTask: (task) =>
          set((state) => ({
            tasks: [...state.tasks, task],
          })),

        updateTask: (taskId, updates) =>
          set((state) => ({
            tasks: state.tasks.map((t) =>
              t.id === taskId ? { ...t, ...updates } : t
            ),
          })),

        deleteTask: (taskId) =>
          set((state) => ({
            tasks: state.tasks.filter((t) => t.id !== taskId),
          })),

        setLoading: (isLoading) => set({ isLoading }),

        setError: (error) => set({ error }),

        clearError: () => set({ error: null }),
      }),
      {
        name: 'project-storage',
        partialize: (state) => ({
          projects: state.projects,
          currentProject: state.currentProject,
        }),
      }
    )
  )
);

export default useProjectStore;

