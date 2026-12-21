
import { useState } from "react";
import "./App.css";

function App() {
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  const API_URL = "http://127.0.0.1:8000/chat";

  
  const sendMessage = async (e) => {
    e.preventDefault();

    const userQuestion = question.trim();

    if (!userQuestion || loading) {
      return;
    }

    
    const userMessage = {
      role: "user",
      text: userQuestion,
    };

    setMessages((previous) => [...previous, userMessage]);
    setQuestion("");
    setLoading(true);

    try {
      
      const response = await fetch(API_URL, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          question: userQuestion,
        }),
      });

      if (!response.ok) {
        throw new Error("Unable to get a response from the server.");
      }

      
      const data = await response.json();

      
      const botMessage = {
        role: "bot",
        status: data.status,
        text: data.answer || data.message || "No answer available.",
        category: data.category,
        score: data.similarity_score,
        matchedQuestion: data.matched_question,
        suggestions: data.suggestions || [],
      };

      setMessages((previous) => [...previous, botMessage]);

    } catch (error) {
      setMessages((previous) => [
        ...previous,
        {
          role: "bot",
          status: "error",
          text: "Sorry, I could not connect to the server. Please try again.",
        },
      ]);

      console.error("Chat error:", error);

    } finally {
      setLoading(false);
    }
  };

  
  const clearChat = () => {
    setMessages([]);
  };

  
  const exampleQuestions = [
    "How can I apply for admission?",
    "What scholarships are available?",
    "How can I prepare for examinations?",
    "What placement opportunities are available?",
  ];

  return (
    <div className="app-container">

      {/* Sidebar */}
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon">🎓</div>
          <h2>College Helpdesk</h2>
        </div>

        <p className="sidebar-description">
          Student Support Portal
        </p>

        <div className="sidebar-section">
          <h3>Available Services</h3>

          <ul>
            <li>📚 Admissions</li>
            <li>📖 Academics</li>
            <li>💼 Placements</li>
            <li>🎓 Scholarships</li>
            <li>📝 Examinations</li>
            <li>🏫 Campus Facilities</li>
          </ul>
        </div>

        <button className="clear-button" onClick={clearChat}>
          Clear Conversation
        </button>

        <p className="sidebar-footer">
          Intelligent College Helpdesk Assistant
        </p>
      </aside>

      {/* Main chat area */}
      <main className="chat-area">

        <header className="chat-header">
          <div>
            <h1>Intelligent College Helpdesk</h1>
            <p>Ask your college-related questions here.</p>
          </div>

          <span className="online-status">
            ● Online
          </span>
        </header>

        <section className="chat-content">

          {messages.length === 0 && (
            <div className="welcome-section">
              <div className="welcome-icon">🎓</div>

              <h2>Welcome to College Helpdesk!</h2>

              <p>
                Hello! I am your virtual college assistant.
                How can I help you today?
              </p>

              <h3>Try asking one of these questions</h3>

              <div className="example-grid">
                {exampleQuestions.map((item, index) => (
                  <button
                    key={index}
                    className="example-button"
                    onClick={() => setQuestion(item)}
                  >
                    {item}
                  </button>
                ))}
              </div>
            </div>
          )}

          {/* Display conversation messages */}
          {messages.map((message, index) => (
            <div
              key={index}
              className={`message-row ${message.role}`}
            >
              <div className="message-bubble">

                <strong>
                  {message.role === "user" ? "You" : "Helpdesk Assistant"}
                </strong>

                <p>{message.text}</p>

                {message.role === "bot" &&
                  message.status === "success" && (
                    <div className="response-details">

                      <p>
                        <strong>Category:</strong> {message.category}
                      </p>

                      {typeof message.score === "number" && (
                        <p>
                          <strong>Matching Score:</strong>{" "}
                          {(message.score * 100).toFixed(2)}%
                        </p>
                      )}

                      {message.matchedQuestion && (
                        <p>
                          <strong>Matched Question:</strong>{" "}
                          {message.matchedQuestion}
                        </p>
                      )}

                      {message.suggestions.length > 0 && (
                        <div>
                          <strong>Related Questions:</strong>

                          <ul>
                            {message.suggestions.map((item, i) => (
                              <li key={i}>
                                {typeof item === "string"
                                  ? item
                                  : item.question}
                              </li>
                            ))}
                          </ul>
                        </div>
                      )}

                    </div>
                  )}

              </div>
            </div>
          ))}

          {loading && (
            <div className="loading-message">
              Assistant is thinking...
            </div>
          )}

        </section>

        {/* Question input */}
        <form className="chat-form" onSubmit={sendMessage}>
          <input
            type="text"
            placeholder="Type your college-related question..."
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            disabled={loading}
          />

          <button type="submit" disabled={loading || !question.trim()}>
            Send
          </button>
        </form>

        <footer className="chat-footer">
          Answers are provided based on the available college knowledge base.
        </footer>

      </main>
    </div>
  );
}

export default App;
