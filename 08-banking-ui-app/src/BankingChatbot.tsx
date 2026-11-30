
import React, { useState, useRef, useEffect } from "react";
import "./BankingChatbot.css";

const API_URL = "http://localhost:6001/banking/chatbot";

type MessageRole = "user" | "assistant";

interface ChatMessage {
  role: MessageRole;
  content: string;
  error?: boolean;
}

interface ChatApiResponse {
  response?: unknown;
  message?: unknown;
  answer?: unknown;
  result?: unknown;
}

export default function BankingChatbot(): React.JSX.Element {
  const [messages, setMessages] = useState<ChatMessage[]>([
    {
      role: "assistant",
      content:
        "Hello! 👋 I'm your personal banking assistant. Ask me anything about your account related queries.",
    },
  ]);

  const [prompt, setPrompt] = useState<string>("");
  const [loading, setLoading] = useState<boolean>(false);

  const chatEndRef = useRef<HTMLDivElement | null>(null);

  useEffect(() => {
    chatEndRef.current?.scrollIntoView({
      behavior: "smooth",
    });
  }, [messages, loading]);

  const sendMessage = async (): Promise<void> => {
    const question = prompt.trim();

    if (!question || loading) return;

    setMessages((prev) => [
      ...prev,
      { role: "user", content: question },
    ]);

    setPrompt("");
    setLoading(true);

    try {
      const url = API_URL
      //const response = await fetch(url);
console.log(url)
const token = 'Bearer ' + localStorage.getItem('token')

console.log('Token to be sent: ', token)
      const response = await  fetch(url, {
      method: "POST",
      body: JSON.stringify({ message: prompt }),
      headers: {
        "Access-Control-Allow-Origin": `*`, // access control header
        "Content-Type": "application/json",
        "Authorization": token
      },
      credentials: "include" // send cookies if needed
    })
    //const s_res = await response.json()
    //console.log('Server response: ',s_res)
      if (!response.ok) {
        throw new Error(`Server error: ${response.status}`);
      }

      const data: ChatApiResponse = await response.json();

      const answer =
        data.response ??
        data.message ??
        data.answer ??
        data.result ??
        "The server returned an empty response.";

      const content =
        typeof answer === "string"
          ? answer
          : JSON.stringify(answer, null, 2) ?? "";

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content,
        },
      ]);
    } catch (error: unknown) {
      const errorMessage =
        error instanceof Error
          ? error.message
          : "An unexpected error occurred.";

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: `Sorry, something went wrong: ${errorMessage}. Please check whether your API server is running.`,
          error: true,
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  const handleKeyDown = (
    e: React.KeyboardEvent<HTMLTextAreaElement>
  ): void => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      void sendMessage();
    }
  };

  const suggestions: string[] = [
    "What is my account balance",
    "What is the last transaction I made",
    "What is my chequebook request status?",
    "How much total amount debited from my account this month?",
  ];

  return (
    <div className="banking-app">
      <aside className="banking-sidebar">
        <div className="brand">
          <span className="brand-icon">₹</span>
          <span>Banking AI</span>
        </div>

        <div className="sidebar-section">
          <p className="sidebar-label">YOUR ASSISTANT</p>

          <div className="sidebar-item active">
            <span>💬</span> Banking Chat
          </div>
        </div>

        <div className="sidebar-bottom">
          <div className="profile">
            <div className="avatar">U</div>
            <div>
              <strong>My Account</strong>
              <small>Personal Finance</small>
            </div>
          </div>
        </div>
      </aside>

      <main className="chat-main">
        <header className="chat-header">
          <div>
            <h2>Personal Banking Assistant</h2>
            <p>Ask questions about your account</p>
          </div>

          <div className="status">
            <span className="status-dot"></span>
            AI Assistant
          </div>
        </header>

        <section className="chat-messages">
          {messages.length === 1 && (
            <div className="welcome">
              <div className="welcome-icon">💰</div>

              <h1>Take control of your bank account.</h1>

              <p>
                Ask me questions about your bank transactions, and savings.
              </p>

              <div className="suggestions">
                {suggestions.map((item) => (
                  <button
                    key={item}
                    onClick={() => setPrompt(item)}
                  >
                    {item} <span>→</span>
                  </button>
                ))}
              </div>
            </div>
          )}

          <div className="message-list">
            {messages.map((message, index) => (
              <div
                key={index}
                className={`message-row ${message.role}`}
              >
                {message.role === "assistant" && (
                  <div className="message-avatar">₹</div>
                )}

                <div
                  className={`message-bubble ${
                    message.error ? "error" : ""
                  }`}
                >
                  <div className="message-author">
                    {message.role === "user"
                      ? "You"
                      : "Banking Assistant"}
                  </div>

                  <div className="message-content">
                    {message.content}
                  </div>
                </div>

                {message.role === "user" && (
                  <div className="user-avatar">U</div>
                )}
              </div>
            ))}

            {loading && (
              <div className="message-row assistant">
                <div className="message-avatar">₹</div>

                <div className="message-bubble">
                  <div className="message-author">
                    Banking Assistant
                  </div>

                  <div className="typing">
                    <span></span>
                    <span></span>
                    <span></span>
                  </div>
                </div>
              </div>
            )}

            <div ref={chatEndRef} />
          </div>
        </section>

        <footer className="chat-footer">
          <div className="input-container">
            <textarea
              value={prompt}
              onChange={(e) => setPrompt(e.target.value)}
              onKeyDown={handleKeyDown}
              placeholder="Ask anything about your bank account..."
              rows={1}
              disabled={loading}
            />

            <button
              className="send-button"
              onClick={() => void sendMessage()}
              disabled={!prompt.trim() || loading}
              aria-label="Send message"
            >
              ↑
            </button>
          </div>

          <p className="footer-hint">
            Press Enter to send · Shift + Enter for a new line
          </p>
        </footer>
      </main>
    </div>
  );
}
