/**
 * ChatInterface - Main chat component for natural language interaction
 *
 * Provides the primary interface for users to interact with the AI system
 * through natural language conversations.
 */

import React, { useState, useRef } from "react";

interface Message {
  id: string;
  role: "user" | "assistant";
  content: string;
  timestamp: Date;
  metadata?: any;
}

interface ChatInterfaceProps {
  conversationId?: string;
  projectId?: string;
  onMessageSent?: (message: string) => void;
}

/**
 * ChatInterface component for natural language project management
 *
 * Features:
 * - Real-time message streaming
 * - Rich message formatting
 * - Action buttons for quick responses
 * - File attachment support
 * - Voice input (future)
 */
export const ChatInterface: React.FC<ChatInterfaceProps> = (props) => {
  // Props will be used when TODO implementation is complete
  const { conversationId, projectId, onMessageSent } = props;

  const [messages] = useState<Message[]>([]);
  const [inputValue, setInputValue] = useState("");
  const [isLoading] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  /**
   * Handle input submission (Enter key or send button)
   */
  const handleSubmit = async (e: React.FormEvent): Promise<void> => {
    e.preventDefault();
    // TODO: Implement submit handler
    // - Use conversationId, projectId, onMessageSent from props
    // - Add user message to UI
    // - Call API endpoint
    // - Stream AI response
    console.log("Submit:", {
      conversationId,
      projectId,
      onMessageSent,
      inputValue,
    });
  };

  return (
    <div className="chat-interface">
      <div className="chat-header">
        <h2>💬 AI Chat Assistant</h2>
        <p>
          Ask me anything about project management, scheduling, or task
          creation!
        </p>
      </div>

      <div className="messages-container" ref={messagesEndRef}>
        {messages.length === 0 ? (
          <div className="welcome-message">
            <h3>👋 Welcome to Agentic Primavera EPPM!</h3>
            <p>
              I'm your AI project management assistant. Here are some things you
              can ask me:
            </p>
            <ul>
              <li>📋 "Create a new project called 'Website Redesign'"</li>
              <li>✅ "Add a task for database migration"</li>
              <li>📊 "Show me the project schedule"</li>
              <li>👥 "Assign John to the frontend tasks"</li>
              <li>⚠️ "What are the critical path tasks?"</li>
            </ul>
          </div>
        ) : (
          messages.map((message) => (
            <div key={message.id} className={`message ${message.role}`}>
              <div className="message-avatar">
                {message.role === "user" ? "👤" : "🤖"}
              </div>
              <div className="message-content">
                <div className="message-text">{message.content}</div>
                <div className="message-timestamp">
                  {new Date(message.timestamp).toLocaleTimeString()}
                </div>
              </div>
            </div>
          ))
        )}
        {isLoading && (
          <div className="message assistant">
            <div className="message-avatar">🤖</div>
            <div className="message-content">
              <div className="typing-indicator">
                <span></span>
                <span></span>
                <span></span>
              </div>
            </div>
          </div>
        )}
      </div>

      <form onSubmit={handleSubmit} className="input-form">
        <input
          type="text"
          value={inputValue}
          onChange={(e) => setInputValue(e.target.value)}
          placeholder="Type your message here..."
          className="message-input"
          disabled={isLoading}
        />
        <button
          type="submit"
          className="send-button"
          disabled={isLoading || !inputValue.trim()}
        >
          {isLoading ? "⏳" : "📤"} Send
        </button>
      </form>
    </div>
  );
};

export default ChatInterface;
