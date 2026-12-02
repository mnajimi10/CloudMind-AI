
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import { useState, useRef, useEffect } from "react";
import {
  Send,
  Bot,
  User,
  FileText,
  Loader2,
  AlertCircle,
  RefreshCw,
} from "lucide-react";

import { apiService, type ChatSource } from "../services/api";
import "../styles/chat.css";

interface Message {
  id: string;
  role: "user" | "assistant";
  content: string;
  sources?: ChatSource[];
}

export default function Chat() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [lastFailedQuestion, setLastFailedQuestion] = useState<string | null>(null);

  const messagesEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({
      behavior: "smooth",
    });
  }, [messages, loading, error]);

  async function sendMessage(question: string) {
    if (!question.trim() || loading) return;

    const userMessage: Message = {
      id: crypto.randomUUID(),
      role: "user",
      content: question,
    };

    setMessages((previous) => [...previous, userMessage]);
    setInput("");
    setLoading(true);
    setError(null);
    setLastFailedQuestion(null);

    try {
      const response = await apiService.sendChatMessage({
        question,
        top_k: 5,
        min_similarity: 0.30,
      });

      const assistantMessage: Message = {
        id: crypto.randomUUID(),
        role: "assistant",
        content: response.answer,
        sources: response.sources,
      };

      setMessages((previous) => [...previous, assistantMessage]);
    } catch (err) {
      console.error("Chat request failed:", err);

      setError(
        "Unable to get a response from CloudMind AI. Please try again."
      );
      setLastFailedQuestion(question);
    } finally {
      setLoading(false);
    }
  }

  function handleSendMessage() {
    void sendMessage(input.trim());
  }

  function handleRetry() {
    if (lastFailedQuestion) {
      void sendMessage(lastFailedQuestion);
    }
  }

  function handleKeyDown(
    event: React.KeyboardEvent<HTMLTextAreaElement>
  ) {
    if (event.key === "Enter" && !event.shiftKey) {
      event.preventDefault();
      handleSendMessage();
    }
  }

  return (
    <div className="chat-page">
      <div className="chat-header">
        <div className="chat-header-icon">
          <Bot size={23} />
        </div>

        <div>
          <h2>CloudMind AI Assistant</h2>
          <p>Ask questions about your Azure infrastructure and costs.</p>
        </div>

        <span className="chat-status">
          <span className="status-dot" />
          AI Assistant
        </span>
      </div>

      <div className="chat-container">
        <div className="chat-messages" aria-live="polite">
          {messages.length === 0 && (
            <div className="chat-welcome">
              <div className="welcome-icon">
                <Bot size={34} />
              </div>

              <h3>Welcome to CloudMind AI</h3>

              <p>
                Your intelligent Azure FinOps assistant.
                Ask questions about your cloud spending,
                resources and infrastructure.
              </p>

              <div className="chat-suggestions">
                {[
                  "What are my highest cloud costs?",
                  "Explain my cloud cost anomalies.",
                  "How can I optimize Azure spending?",
                ].map((suggestion) => (
                  <button
                    key={suggestion}
                    onClick={() => setInput(suggestion)}
                  >
                    {suggestion}
                  </button>
                ))}
              </div>
            </div>
          )}

          {messages.map((message) => (
            <div
              key={message.id}
              className={`chat-message ${message.role}`}
            >
              <div className="message-avatar">
                {message.role === "assistant" ? (
                  <Bot size={18} />
                ) : (
                  <User size={18} />
                )}
              </div>

              <div className="message-content">
                <div className="message-role">
                  {message.role === "assistant" ? "CloudMind AI" : "You"}
                </div>

                <div className="message-text">
                  {message.role === "assistant" ? (
                    <ReactMarkdown remarkPlugins={[remarkGfm]}>
                      {message.content}
                    </ReactMarkdown>
                  ) : (
                    message.content
                  )}
                </div>

                {message.sources && message.sources.length > 0 && (
                  <div className="message-sources">
                    <h4>
                      <FileText size={15} />
                      Retrieved Sources
                    </h4>

                    {message.sources.map((source) => (
                      <div
                        key={source.chunk_id}
                        className="source-item"
                      >
                        <span>{source.source}</span>
                        <span className="source-score">
                          {(source.similarity * 100).toFixed(1)}%
                        </span>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            </div>
          ))}

          {loading && (
            <div className="chat-message assistant">
              <div className="message-avatar">
                <Bot size={18} />
              </div>

              <div className="message-content">
                <div className="message-role">CloudMind AI</div>

                <div className="typing-indicator">
                  <Loader2 size={16} className="spin" />
                  Analyzing your question...
                </div>
              </div>
            </div>
          )}

          <div ref={messagesEndRef} />
        </div>

        {error && (
          <div className="chat-error" role="alert">
            <AlertCircle size={16} />
            <span>{error}</span>

            <button
              onClick={handleRetry}
              disabled={loading}
              aria-label="Retry last message"
            >
              <RefreshCw size={15} />
              Retry
            </button>
          </div>
        )}

        <div className="chat-input-container">
          <textarea
            value={input}
            onChange={(event) => setInput(event.target.value)}
            onKeyDown={handleKeyDown}
            placeholder="Ask CloudMind AI a question..."
            aria-label="Your message"
            rows={2}
            disabled={loading}
          />

          <button
            onClick={handleSendMessage}
            disabled={!input.trim() || loading}
            aria-label="Send message"
          >
            {loading ? (
              <Loader2 size={19} className="spin" />
            ) : (
              <Send size={19} />
            )}
          </button>
        </div>

        <p className="chat-disclaimer">
          CloudMind AI can make mistakes. Verify important information.
        </p>
      </div>
    </div>
  );
}
