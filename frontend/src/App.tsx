/**
 * Main App component with routing and layout
 *
 * Provides the core application structure, navigation, and route management
 */

import React, { useState } from "react";
import { Routes, Route, Link, useNavigate } from "react-router-dom";
import ChatInterface from "./components/Chat/ChatInterface";
import ProjectDashboard from "./components/Dashboard/ProjectDashboard";
import GanttChart from "./components/Gantt/GanttChart";
import { useProjectStore } from "./store/projectStore";

/**
 * Main App component
 *
 * Features:
 * - Navigation sidebar
 * - Route management
 * - Project selection
 * - Responsive layout
 */
const App: React.FC = () => {
  const navigate = useNavigate();
  const { projects, currentProject, setCurrentProject } = useProjectStore();
  const [is_sidebar_open, set_is_sidebar_open] = useState(true);

  const handle_project_select = (project_id: string): void => {
    const selected_project = projects.find((p) => p.id === project_id);
    if (selected_project) {
      setCurrentProject(selected_project);
      navigate(`/dashboard/${project_id}`);
    }
  };

  const toggle_sidebar = (): void => {
    set_is_sidebar_open(!is_sidebar_open);
  };

  return (
    <div className="app-container">
      {/* Header */}
      <header className="app-header">
        <div className="header-left">
          <button
            onClick={toggle_sidebar}
            className="menu-button"
            aria-label="Toggle menu"
          >
            ☰
          </button>
          <h1 className="app-title">🚀 Agentic Primavera EPPM</h1>
        </div>
        <div className="header-right">
          {currentProject && (
            <div className="current-project">
              <span className="project-badge">📊 {currentProject.name}</span>
            </div>
          )}
        </div>
      </header>

      <div className="app-body">
        {/* Sidebar Navigation */}
        {is_sidebar_open && (
          <aside className="sidebar">
            <nav className="nav-menu">
              <Link to="/" className="nav-link">
                💬 Chat
              </Link>
              {currentProject && (
                <>
                  <Link
                    to={`/dashboard/${currentProject.id}`}
                    className="nav-link"
                  >
                    📊 Dashboard
                  </Link>
                  <Link to={`/gantt/${currentProject.id}`} className="nav-link">
                    📈 Gantt Chart
                  </Link>
                </>
              )}
            </nav>

            {/* Project Selector */}
            <div className="project-selector">
              <h3 className="section-title">Projects</h3>
              {projects.length === 0 ? (
                <p className="empty-message">
                  No projects yet. Create one via chat!
                </p>
              ) : (
                <ul className="project-list">
                  {projects.map((project) => (
                    <li
                      key={project.id}
                      className={`project-item ${
                        currentProject?.id === project.id ? "active" : ""
                      }`}
                      onClick={() => handle_project_select(project.id)}
                    >
                      <span className="project-status">
                        {project.status === "active" ? "🟢" : "🔵"}
                      </span>
                      <span className="project-name">{project.name}</span>
                    </li>
                  ))}
                </ul>
              )}
            </div>
          </aside>
        )}

        {/* Main Content Area */}
        <main className="main-content">
          <Routes>
            <Route
              path="/"
              element={<ChatInterface projectId={currentProject?.id} />}
            />
            <Route
              path="/dashboard/:projectId"
              element={
                currentProject ? (
                  <ProjectDashboard projectId={currentProject.id} />
                ) : (
                  <div className="empty-state">
                    <h2>No Project Selected</h2>
                    <p>
                      Please select a project from the sidebar or create one via
                      chat.
                    </p>
                  </div>
                )
              }
            />
            <Route
              path="/gantt/:projectId"
              element={
                currentProject ? (
                  <GanttChart projectId={currentProject.id} />
                ) : (
                  <div className="empty-state">
                    <h2>No Project Selected</h2>
                    <p>Please select a project from the sidebar.</p>
                  </div>
                )
              }
            />
            <Route
              path="*"
              element={
                <div className="empty-state">
                  <h2>404 - Page Not Found</h2>
                  <Link to="/" className="back-link">
                    Go to Chat
                  </Link>
                </div>
              }
            />
          </Routes>
        </main>
      </div>
    </div>
  );
};

export default App;
