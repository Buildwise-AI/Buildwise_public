import React, { useState, useRef, useEffect } from 'react';
import './App.css';

const API_BASE_URL = 'http://127.0.0.1:5000';

function App() {
  const [message, setMessage] = useState('');
  const [chatStarted, setChatStarted] = useState(false);
  const [messages, setMessages] = useState([]);
  const [sessionId, setSessionId] = useState(null);
  const [isExporting, setIsExporting] = useState(false);
  const textareaRef = useRef(null);
  const messagesEndRef = useRef(null);

  // Initialize session when component mounts
  useEffect(() => {
    const initializeSession = async () => {
      // Don't initialize if we already have a session ID
      if (sessionId && sessionId !== 'error') {
        console.log('Session already initialized:', sessionId);
        return;
      }

      try {
        console.log('Attempting to initialize session...');
        const response = await fetch(`${API_BASE_URL}/start_session`, {
          method: 'GET',
          headers: {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
          },
          mode: 'cors',
          credentials: 'include'
        });
        console.log('Response received:', response);
        
        if (!response.ok) {
          throw new Error(`Failed to start session: ${response.status} ${response.statusText}`);
        }
        
        const data = await response.json();
        console.log('Session data received:', data);
        
        if (data && data.session_id) {
          setSessionId(data.session_id);
          console.log('Session ID set:', data.session_id);
        } else {
          throw new Error('No session ID in response');
        }
      } catch (error) {
        console.error('Error starting session:', error);
        setSessionId('error');
      }
    };

    initializeSession();
  }, []);

  const adjustTextareaHeight = () => {
    const textarea = textareaRef.current;
    if (textarea) {
      textarea.style.height = 'auto';
      textarea.style.height = `${textarea.scrollHeight}px`;
    }
  };

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    adjustTextareaHeight();
  }, [message]);

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const generateBotResponse = async (userMessage) => {
    try {
      console.log('Sending query to backend:', {
        query: userMessage,
        session_id: sessionId
      });

      const response = await fetch(`${API_BASE_URL}/query`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Accept': 'application/json',
        },
        mode: 'cors',
        credentials: 'include',
        body: JSON.stringify({
          query: userMessage,
          session_id: sessionId
        })
      });

      console.log('Response received:', response);

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status} ${response.statusText}`);
      }

      const data = await response.json();
      console.log('Response data:', data);

      if (!data.answer) {
        throw new Error('No answer field in response');
      }

      return data.answer;
    } catch (error) {
      console.error('Error getting bot response:', error);
      return "I apologize, but I encountered an error processing your request. Please try again.";
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!message.trim() || !sessionId) return;

    // Add user message
    const userMessage = { type: 'user', content: message };
    setMessages(prev => [...prev, userMessage]);
    setChatStarted(true);
    setMessage('');

    // Show loading state
    setMessages(prev => [...prev, { type: 'bot', content: '...' }]);

    // Get bot response
    const botResponse = await generateBotResponse(message);
    
    // Replace loading message with actual response
    setMessages(prev => [...prev.slice(0, -1), { type: 'bot', content: botResponse }]);
  };

  const handleExport = async () => {
    if (!sessionId) return;
    
    setIsExporting(true);
    try {
      const response = await fetch(`${API_BASE_URL}/get_session_logs/${sessionId}`, {
        method: 'GET',
        headers: {
          'Content-Type': 'application/json',
          'Accept': 'application/json',
        },
        mode: 'cors',
        credentials: 'include'
      });
      
      if (!response.ok) {
        throw new Error('Failed to fetch session logs');
      }

      const data = await response.json();
      
      // Format the logs into readable text
      const formatDate = (timestamp) => {
        return new Date(timestamp).toLocaleString();
      };

      let textContent = `BuildWise AI Chat Session\n`;
      textContent += `======================\n\n`;
      textContent += `Session ID: ${data.session_id}\n`;
      textContent += `Created: ${formatDate(data.created_at)}\n`;
      textContent += `Last Updated: ${formatDate(data.last_updated)}\n\n`;
      textContent += `Chat History\n`;
      textContent += `============\n\n`;

      data.interactions.forEach((interaction, index) => {
        textContent += `[${formatDate(interaction.timestamp)}]\n`;
        textContent += `User: ${interaction.query}\n\n`;
        textContent += `BuildWise AI: ${interaction.response}\n`;
        textContent += `${'-'.repeat(50)}\n\n`;
      });
      
      // Create blob and download
      const blob = new Blob([textContent], { type: 'text/plain' });
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `buildwise-chat-${sessionId}.txt`;
      document.body.appendChild(a);
      a.click();
      window.URL.revokeObjectURL(url);
      document.body.removeChild(a);
    } catch (error) {
      console.error('Error exporting chat:', error);
      alert('Failed to export chat. Please try again.');
    } finally {
      setIsExporting(false);
    }
  };

  // Don't render anything until we have a session ID
  if (!sessionId) {
    return (
      <div className="app">
        <div className="loading">
          {sessionId === 'error' ? 
            'Failed to initialize chat. Please refresh the page.' : 
            'Initializing chat...'}
        </div>
      </div>
    );
  }

  return (
    <div className="app">
      {chatStarted && (
        <button 
          onClick={handleExport} 
          className="export-button"
          disabled={isExporting}
        >
          Export Chat
        </button>
      )}
      <div className="container">
        {!chatStarted && (
          <>
            {/* Logo and Welcome Message */}
            <div className="header">
              <div className="logo">
                <img src="/logo.jpeg" alt="BuildWise AI Logo" className="logo-image" />
              </div>
              <div className="welcome-text">
                <h1>Welcome to <span>BuildWise AI</span></h1>
                <p>An AI Chatbot that provides comprehensive knowledge of Chapter 19: Concrete of the International Building Codes 2018 Edition.</p>
              </div>
            </div>

            {/* Example Cards */}
            <div className="cards">
              <div 
                className="card" 
                onClick={() => {
                  setMessage("If a project requires 100 cubic yards (76.4 m³) of shotcrete per day, how many strength test specimens must be taken per shift?");
                  textareaRef.current?.focus();
                }}
              >
                <h3>Ask a question</h3>
                <p>If a project requires 100 cubic yards (76.4 m³) of shotcrete per day, how many strength test specimens must be taken per shift?</p>
              </div>
            </div>
          </>
        )}

        {/* Chat Messages */}
        {chatStarted && (
          <div className="chat-messages">
            {messages.map((msg, index) => (
              <div key={index} className={`message ${msg.type}`}>
                <div className="message-content">
                  {msg.content.split('\n').map((line, i) => (
                    <p key={i}>{line}</p>
                  ))}
                </div>
              </div>
            ))}
            <div ref={messagesEndRef} />
          </div>
        )}

        {/* Message Input */}
        <form className="message-form" onSubmit={handleSubmit}>
          <div className="input-container">
            <textarea
              ref={textareaRef}
              value={message}
              onChange={(e) => setMessage(e.target.value)}
              placeholder="Send a message..."
              className="message-input"
              rows={1}
              onKeyDown={(e) => {
                if (e.key === 'Enter' && !e.shiftKey) {
                  e.preventDefault();
                  handleSubmit(e);
                }
              }}
            />
            <div className="input-buttons">
              <button type="submit" className="send-button">
                <svg viewBox="0 0 24 24" width="20" height="20">
                  <path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z"/>
                </svg>
              </button>
            </div>
          </div>
        </form>
      </div>
    </div>
  );
}

export default App;
