import React, { useState, useRef, useEffect, useCallback } from "react";
import BrowserOnly from '@docusaurus/BrowserOnly';

// Simple loading spinner component
const LoadingSpinner = ({ size = "medium", color = "#fff" }) => {
  const sizeMap = {
    small: "16px",
    medium: "24px",
    large: "32px"
  };
  
  const spinnerSize = sizeMap[size] || sizeMap.medium;
  
  return (
    <div 
      style={{
        width: spinnerSize,
        height: spinnerSize,
        border: `2px solid rgba(255, 255, 255, 0.3)`,
        borderTop: `2px solid ${color}`,
        borderRadius: "50%",
        animation: "spin 1s linear infinite",
        display: "inline-block"
      }}
    />
  );
};

// Add animation styles to the document head
const addAnimationStyles = () => {
  if (typeof document !== 'undefined') {
    const styleId = 'chatbot-animations';
    if (!document.getElementById(styleId)) {
      const style = document.createElement('style');
      style.id = styleId;
      style.innerHTML = `
        @keyframes spin {
          0% { transform: rotate(0deg); }
          100% { transform: rotate(360deg); }
        }
        @keyframes pulse {
          0% { box-shadow: 0 0 0 0 rgba(0, 119, 255, 0.4); }
          70% { box-shadow: 0 0 0 12px rgba(0, 119, 255, 0); }
          100% { box-shadow: 0 0 0 0 rgba(0, 119, 255, 0); }
        }
        @keyframes bounce {
          0%, 100% { transform: translateY(0); }
          50% { transform: translateY(-5px); }
        }
        @keyframes fadeIn {
          from { opacity: 0; transform: translateY(10px); }
          to { opacity: 1; transform: translateY(0); }
        }
      `;
      document.head.appendChild(style);
    }
  }
};

function ChatbotComponent() {
  // Initialize animation styles
  useEffect(() => {
    addAnimationStyles();
  }, []);

  const [open, setOpen] = useState(false);
  const [messages, setMessages] = useState([
    { 
      role: "assistant", 
      content: "👋 Hi! I'm your AI assistant. I can help you understand the textbook content. Ask me anything!" 
    },
  ]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const [isTyping, setIsTyping] = useState(false);
  const messagesEndRef = useRef(null);

  const scrollToBottom = useCallback(() => {
    if (messagesEndRef.current) {
      messagesEndRef.current.scrollIntoView({ behavior: "smooth" });
    }
  }, []);

  useEffect(() => {
    scrollToBottom();
  }, [messages, scrollToBottom]);

  const sendMessage = useCallback(async () => {
    if (!input.trim() || loading) return;

    const userMessage = {
      role: "user",
      content: input,
      timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
    };
    setMessages((prev) => [...prev, userMessage]);
    setInput("");
    setLoading(true);
    setIsTyping(true);

    try {
      // Get the backend API URL from environment or use default
      const backendUrl = process.env.REACT_APP_API_URL || 'http://localhost:8000';
      const response = await fetch(`${backendUrl}/api/v1/chat/query`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          query: input,
          session_id: 'default-session' // In a real app, you'd manage session IDs
        })
      });

      if (!response.ok) {
        // If the backend is not available, provide a more specific fallback response
        if (response.status === 404 || response.status >= 500) {
          // Backend is not available, provide a more specific response based on the query
          const specificResponse = generateSpecificResponse(input);

          const botMessage = {
            role: "assistant",
            content: specificResponse,
            sources: [],
            confidence: 0.8,
            timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
          };

          setMessages((prev) => [...prev, botMessage]);
          setLoading(false);
          setIsTyping(false);
          return;
        } else {
          // For other errors, try to provide a specific response
          const specificResponse = generateSpecificResponse(input);

          const botMessage = {
            role: "assistant",
            content: specificResponse,
            sources: [],
            confidence: 0.6,
            timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
          };

          setMessages((prev) => [...prev, botMessage]);
          setLoading(false);
          setIsTyping(false);
          return;
        }
      }

      const data = await response.json();

      // Handle the response from the backend
      const botMessage = {
        role: "assistant",
        content: data.response || data.response_text || "I received your message but couldn't generate a response.",
        sources: data.sources || [],
        confidence: data.confidence || data.confidence_score || 0.9,
        timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
      };

      setMessages((prev) => [...prev, botMessage]);
      setLoading(false);
      setIsTyping(false);
    } catch (err) {
      console.error("Chat error:", err);
      // Provide a more specific fallback response based on the query content
      const specificResponse = generateSpecificResponse(input);

      const botMessage = {
        role: "assistant",
        content: specificResponse,
        sources: [],
        confidence: 0.7,
        timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
      };

      setMessages((prev) => [...prev, botMessage]);
      setLoading(false);
      setIsTyping(false);
    }
  }, [input, loading]);

  const handleKeyDown = useCallback((e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  }, [sendMessage]);

  // Function to generate more specific responses based on query content
  const generateSpecificResponse = (query) => {
    const lowerQuery = query.toLowerCase();

    // Create a more dynamic response based on query content
    if (lowerQuery.includes('hello') || lowerQuery.includes('hi') || lowerQuery.includes('hey')) {
      return `Hello! I'm your AI assistant for the Physical AI & Humanoid Robotics textbook. I can help explain concepts about ROS 2, perception systems, navigation, control algorithms, and hardware components. What would you like to know?`;
    } else if (lowerQuery.includes('ros') || lowerQuery.includes('robot operating system')) {
      if (lowerQuery.includes('what') || lowerQuery.includes('is')) {
        return `ROS 2 (Robot Operating System 2) is a flexible framework for writing robot software. It provides libraries and tools to help create robot applications. ROS 2 is the next generation of ROS with improved features for security, real-time operation, and multi-robot systems. It implements a publish-subscribe communication pattern using topics, and supports multiple programming languages including C++ and Python.`;
      } else if (lowerQuery.includes('how') || lowerQuery.includes('work')) {
        return `ROS 2 works by providing a middleware layer that enables communication between different robot software components. It uses a distributed architecture where nodes (processes) communicate through topics (publish/subscribe), services (request/response), and actions (goal-based communication). This allows for modular robot software design and hardware abstraction.`;
      } else {
        return `ROS 2 (Robot Operating System 2) is a flexible framework for writing robot software. It provides libraries and tools to help create robot applications. ROS 2 is the next generation of ROS with improved features for security, real-time operation, and multi-robot systems. It implements a publish-subscribe communication pattern using topics, and supports multiple programming languages including C++ and Python.`;
      }
    } else if (lowerQuery.includes('ai') || lowerQuery.includes('artificial intelligence') || lowerQuery.includes('machine learning')) {
      if (lowerQuery.includes('what') || lowerQuery.includes('is')) {
        return `AI in robotics involves applying artificial intelligence techniques to enable robots to perceive, reason, plan, and act in complex environments. This includes areas like computer vision, natural language processing, and machine learning. Common approaches include supervised learning, unsupervised learning, and reinforcement learning.`;
      } else if (lowerQuery.includes('how') || lowerQuery.includes('used')) {
        return `AI is used in robotics for perception (understanding the environment), planning (deciding what actions to take), control (executing actions), and learning (improving performance over time). Common applications include object recognition, path planning, natural language interaction, and adaptive control.`;
      } else {
        return `AI in robotics involves applying artificial intelligence techniques to enable robots to perceive, reason, plan, and act in complex environments. This includes areas like computer vision, natural language processing, and machine learning. Common approaches include supervised learning, unsupervised learning, and reinforcement learning.`;
      }
    } else if (lowerQuery.includes('perception') || lowerQuery.includes('sensor') || lowerQuery.includes('lidar') || lowerQuery.includes('camera')) {
      if (lowerQuery.includes('what') || lowerQuery.includes('is')) {
        return `Perception in robotics involves enabling robots to understand their environment through various sensors like cameras, lidar, and IMUs. This is a critical component for autonomous operation, allowing robots to detect objects, navigate spaces, and interact with their surroundings. Computer vision enables robots to interpret and understand visual information from the world around them.`;
      } else if (lowerQuery.includes('how') || lowerQuery.includes('work')) {
        return `Robotic perception works by using sensors to gather data about the environment and then processing this data using algorithms. Cameras capture visual information, lidar measures distances using laser light, and IMUs measure motion and orientation. These sensor readings are fused together to create a comprehensive understanding of the robot's surroundings.`;
      } else {
        return `Perception in robotics involves enabling robots to understand their environment through various sensors like cameras, lidar, and IMUs. This is a critical component for autonomous operation, allowing robots to detect objects, navigate spaces, and interact with their surroundings. Computer vision enables robots to interpret and understand visual information from the world around them.`;
      }
    } else if (lowerQuery.includes('navigation') || lowerQuery.includes('path') || lowerQuery.includes('mapping')) {
      if (lowerQuery.includes('what') || lowerQuery.includes('is')) {
        return `Navigation in robotics involves the ability of a robot to move autonomously from one location to another. This typically involves perception, mapping, path planning, and motion control components. Common approaches include SLAM (Simultaneous Localization and Mapping) for creating maps of unknown environments.`;
      } else if (lowerQuery.includes('how') || lowerQuery.includes('work')) {
        return `Robot navigation works by first mapping the environment using sensors, then localizing the robot within that map. Path planning algorithms find the optimal route from the current location to the goal, and motion control executes the movement while avoiding obstacles and adjusting to changes in the environment.`;
      } else {
        return `Navigation in robotics involves the ability of a robot to move autonomously from one location to another. This typically involves perception, mapping, path planning, and motion control components. Common approaches include SLAM (Simultaneous Localization and Mapping) for creating maps of unknown environments.`;
      }
    } else if (lowerQuery.includes('control') || lowerQuery.includes('motion planning') || lowerQuery.includes('actuator')) {
      if (lowerQuery.includes('what') || lowerQuery.includes('is')) {
        return `Robot control involves algorithms and systems that determine how a robot moves and behaves. Motion planning focuses on finding collision-free paths for robots to navigate through their environment. This includes trajectory generation, feedback control, and coordination of multiple actuators.`;
      } else if (lowerQuery.includes('how') || lowerQuery.includes('work')) {
        return `Robot control works by using feedback loops to adjust the robot's actions based on sensor data. Motion planning algorithms calculate the desired path, and control algorithms execute the movements while maintaining stability and accuracy. This often involves PID controllers, model predictive control, or other advanced control techniques.`;
      } else {
        return `Robot control involves algorithms and systems that determine how a robot moves and behaves. Motion planning focuses on finding collision-free paths for robots to navigate through their environment. This includes trajectory generation, feedback control, and coordination of multiple actuators.`;
      }
    } else if (lowerQuery.includes('hardware') || lowerQuery.includes('actuator') || lowerQuery.includes('motor')) {
      if (lowerQuery.includes('what') || lowerQuery.includes('is')) {
        return `Hardware in robotics encompasses the physical components of robotic systems, including actuators, sensors, processors, and structural elements. Common actuators include servo motors, stepper motors, and hydraulic/pneumatic systems. Sensors include cameras, lidar, IMUs, force/torque sensors, and tactile sensors.`;
      } else if (lowerQuery.includes('how') || lowerQuery.includes('choose')) {
        return `When choosing robotic hardware, consider factors like payload capacity, precision requirements, power consumption, environmental conditions, and cost. For actuators, consider torque/speed requirements. For sensors, consider accuracy, range, and update rates. The hardware should match the specific application requirements.`;
      } else {
        return `Hardware in robotics encompasses the physical components of robotic systems, including actuators, sensors, processors, and structural elements. Common actuators include servo motors, stepper motors, and hydraulic/pneumatic systems. Sensors include cameras, lidar, IMUs, force/torque sensors, and tactile sensors.`;
      }
    } else if (lowerQuery.includes('ethics') || lowerQuery.includes('safety')) {
      if (lowerQuery.includes('what') || lowerQuery.includes('is')) {
        return `Ethics and safety in robotics are critical considerations that involve ensuring robots operate safely around humans and make ethical decisions. This includes fail-safe mechanisms, ethical programming, and human-robot interaction protocols. Safety standards like ISO 13482 address service robots interacting with humans.`;
      } else if (lowerQuery.includes('how') || lowerQuery.includes('ensure')) {
        return `Safety in robotics is ensured through multiple layers of protection: hardware safety (emergency stops, physical guards), software safety (collision detection, speed limits), and operational safety (training, procedures). Ethical considerations include transparency, accountability, and ensuring robots respect human values and rights.`;
      } else {
        return `Ethics and safety in robotics are critical considerations that involve ensuring robots operate safely around humans and make ethical decisions. This includes fail-safe mechanisms, ethical programming, and human-robot interaction protocols. Safety standards like ISO 13482 address service robots interacting with humans.`;
      }
    } else if (lowerQuery.includes('digital twin') || lowerQuery.includes('simulation')) {
      if (lowerQuery.includes('what') || lowerQuery.includes('is')) {
        return `A digital twin in robotics is a virtual replica of a physical robot or robotic system. It allows for simulation, testing, and optimization of robot behavior in a virtual environment before deployment in the real world. Common simulation environments include Gazebo, Unity, and NVIDIA Isaac Sim.`;
      } else if (lowerQuery.includes('how') || lowerQuery.includes('used')) {
        return `Digital twins in robotics are used for testing algorithms, validating designs, training AI models, and predicting system behavior before physical implementation. This reduces development time and costs while improving safety by identifying potential issues in simulation rather than on physical hardware.`;
      } else {
        return `A digital twin in robotics is a virtual replica of a physical robot or robotic system. It allows for simulation, testing, and optimization of robot behavior in a virtual environment before deployment in the real world. Common simulation environments include Gazebo, Unity, and NVIDIA Isaac Sim.`;
      }
    } else if (lowerQuery.includes('computer vision') || lowerQuery.includes('cv')) {
      if (lowerQuery.includes('what') || lowerQuery.includes('is')) {
        return `Computer vision in robotics enables robots to interpret and understand visual information from the world around them. This includes tasks like object detection, recognition, tracking, and scene understanding. Common techniques include convolutional neural networks (CNNs), feature detection, and stereo vision.`;
      } else if (lowerQuery.includes('how') || lowerQuery.includes('work')) {
        return `Computer vision in robotics works by processing images from cameras using algorithms to extract meaningful information. This includes detecting edges, identifying objects, estimating depth, tracking movement, and understanding scenes. Deep learning techniques like CNNs are commonly used for object recognition and classification.`;
      } else {
        return `Computer vision in robotics enables robots to interpret and understand visual information from the world around them. This includes tasks like object detection, recognition, tracking, and scene understanding. Common techniques include convolutional neural networks (CNNs), feature detection, and stereo vision.`;
      }
    } else if (lowerQuery.includes('thank') || lowerQuery.includes('thanks')) {
      return `You're welcome! If you have any more questions about robotics, AI, or related topics, feel free to ask. The AI Textbook covers modules on ROS 2, perception systems, navigation, control algorithms, and hardware components.`;
    } else {
      // General fallback response that still acknowledges the specific query
      return `I received your query: "${query}". This is a simulated response because the backend RAG system is not currently available. In a real implementation, this would connect to the textbook knowledge base to provide an answer based on the course content. The AI Textbook covers topics in Physical AI & Humanoid Robotics including ROS 2, perception systems, navigation, control algorithms, and hardware components. Try asking about specific topics like ROS 2, AI, perception, navigation, or control systems for more detailed responses.`;
    }
  };

  const quickQuestions = [
    "What is ROS 2?",
    "Explain digital twins",
    "How does AI control robots?",
    "What is VLA in robotics?"
  ];

  const handleQuickQuestion = useCallback((question) => {
    setInput(question);
  }, []);

  return (
    <div style={{ 
      position: "fixed", 
      bottom: 20, 
      right: 20, 
      zIndex: 999999,
      fontFamily: "'Inter', system-ui, -apple-system, sans-serif"
    }}>
      {!open && (
        <button
          onClick={() => setOpen(true)}
          style={{
            width: 70,
            height: 70,
            borderRadius: "50%",
            background: "linear-gradient(135deg, #0077ff, #00d4ff)",
            color: "#fff",
            fontSize: 28,
            border: "none",
            cursor: "pointer",
            boxShadow: "0 6px 20px rgba(0, 119, 255, 0.5)",
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            transition: "all 0.3s ease",
            animation: "pulse 2s infinite",
            outline: "none",
            overflow: "visible"
          }}
          onMouseEnter={(e) => {
            e.target.style.transform = "scale(1.1)";
            e.target.style.boxShadow = "0 8px 25px rgba(0, 119, 255, 0.7)";
          }}
          onMouseLeave={(e) => {
            e.target.style.transform = "scale(1)";
            e.target.style.boxShadow = "0 6px 20px rgba(0, 119, 255, 0.5)";
          }}
        >
          <span style={{ position: 'relative' }}>
            🤖
            <span style={{
              position: 'absolute',
              top: '-5px',
              right: '-5px',
              width: '18px',
              height: '18px',
              background: '#10b981',
              borderRadius: '50%',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              fontSize: '10px',
              color: 'white',
              border: '2px solid #1f2937',
              fontWeight: 'bold'
            }}>
              AI
            </span>
          </span>
        </button>
      )}

      {open && (
        <div
          style={{
            width: 420,
            height: 600,
            background: "linear-gradient(160deg, #0f0f1a 0%, #1a1a2e 100%)",
            borderRadius: 20,
            boxShadow: "0 15px 50px rgba(0, 0, 0, 0.6)",
            display: "flex",
            flexDirection: "column",
            border: "1px solid rgba(0, 212, 255, 0.3)",
            overflow: "hidden",
            fontFamily: "'Inter', system-ui, -apple-system, sans-serif",
            position: "absolute",
            bottom: 80,
            right: 0,
            zIndex: 999999
          }}
        >
          {/* Header */}
          <div
            style={{
              padding: "18px 20px",
              background: "linear-gradient(90deg, #0077ff, #00d4ff)",
              color: "#fff",
              display: "flex",
              justifyContent: "space-between",
              alignItems: "center",
              borderBottom: "1px solid rgba(255, 255, 255, 0.1)"
            }}
          >
            <div style={{ display: "flex", alignItems: "center", gap: "12px" }}>
              <div style={{
                width: 40,
                height: 40,
                borderRadius: "50%",
                background: "rgba(255, 255, 255, 0.15)",
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
                fontSize: "1.2rem"
              }}>
                🤖
              </div>
              <div>
                <h3 style={{ 
                  margin: 0, 
                  fontWeight: "700", 
                  fontSize: "1.1rem",
                  background: "linear-gradient(to right, #ffffff, #a5f3fc)",
                  WebkitBackgroundClip: "text",
                  WebkitTextFillColor: "transparent"
                }}>
                  AI Assistant
                </h3>
                <div style={{ 
                  fontSize: "0.7rem", 
                  opacity: 0.8, 
                  marginTop: "2px",
                  fontWeight: "400"
                }}>
                  Powered by RAG Technology
                </div>
              </div>
            </div>
            <button
              onClick={() => setOpen(false)}
              style={{
                background: "rgba(255, 255, 255, 0.2)",
                border: "none",
                color: "#fff",
                borderRadius: "50%",
                width: 36,
                height: 36,
                cursor: "pointer",
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
                fontWeight: "bold",
                transition: "all 0.2s ease",
                outline: "none"
              }}
              onMouseEnter={(e) => {
                e.target.style.background = "rgba(255, 255, 255, 0.3)";
                e.target.style.transform = "scale(1.1)";
              }}
              onMouseLeave={(e) => {
                e.target.style.background = "rgba(255, 255, 255, 0.2)";
                e.target.style.transform = "scale(1)";
              }}
            >
              ✕
            </button>
          </div>

          {/* Messages */}
          <div
            style={{
              flex: 1,
              padding: "20px 15px 10px",
              overflowY: "auto",
              display: "flex",
              flexDirection: "column",
              gap: "15px",
              background: "rgba(0, 0, 0, 0.1)"
            }}
          >
            {messages.map((message, i) => (
              <div
                key={i}
                style={{
                  display: "flex",
                  justifyContent: message.role === "user" ? "flex-end" : "flex-start",
                }}
              >
                <div
                  style={{
                    maxWidth: "85%",
                    padding: "15px 20px",
                    borderRadius: message.role === "user" 
                      ? "20px 20px 5px 20px" 
                      : "20px 20px 20px 5px",
                    background: message.role === "user"
                      ? "linear-gradient(135deg, #2563eb, #3b82f6)"
                      : "linear-gradient(135deg, #1e293b, #334155)",
                    color: message.role === "user" ? "#fff" : "#e2e8f0",
                    border: message.role === "user"
                      ? "1px solid rgba(37, 99, 235, 0.3)"
                      : "1px solid rgba(255, 255, 255, 0.1)",
                    boxShadow: "0 4px 12px rgba(0, 0, 0, 0.15)",
                    position: "relative",
                    overflow: "hidden"
                  }}
                >
                  {/* Message bubble arrow */}
                  <div style={{
                    position: "absolute",
                    width: 0,
                    height: 0,
                    borderStyle: "solid",
                    borderWidth: message.role === "user" 
                      ? "8px 0 8px 10px" 
                      : "8px 10px 8px 0",
                    borderColor: "transparent",
                    left: message.role === "user" ? "auto" : "-10px",
                    right: message.role === "user" ? "-10px" : "auto",
                    top: "10px",
                    borderTopColor: "transparent",
                    borderBottomColor: "transparent",
                    borderLeftColor: message.role === "user" ? "transparent" : "linear-gradient(135deg, #1e293b, #334155)",
                    borderRightColor: message.role === "user" ? "linear-gradient(135deg, #2563eb, #3b82f6)" : "transparent",
                  }}></div>
                  
                  <div style={{ 
                    whiteSpace: "pre-wrap", 
                    lineHeight: "1.5", 
                    position: "relative",
                    zIndex: 1
                  }}>
                    {message.content}
                  </div>

                  {/* Confidence indicator */}
                  {message.confidence !== null && (
                    <div style={{
                      fontSize: "0.7rem",
                      opacity: 0.8,
                      marginTop: "8px",
                      textAlign: "right",
                      display: "flex",
                      alignItems: "center",
                      justifyContent: "flex-end",
                      gap: "5px"
                    }}>
                      <span>Confidence:</span>
                      <div style={{
                        width: "60px",
                        height: "6px",
                        background: "rgba(255, 255, 255, 0.2)",
                        borderRadius: "3px",
                        overflow: "hidden"
                      }}>
                        <div style={{
                          width: `${message.confidence * 100}%`,
                          height: "100%",
                          background: message.confidence > 0.7 
                            ? "#10b981" 
                            : message.confidence > 0.4 
                              ? "#f59e0b" 
                              : "#ef4444",
                          transition: "width 0.5s ease"
                        }}></div>
                      </div>
                      <span>{(message.confidence * 100).toFixed(0)}%</span>
                    </div>
                  )}

                  {/* Sources */}
                  {message.sources && message.sources.length > 0 && (
                    <div style={{
                      marginTop: "12px",
                      paddingTop: "12px",
                      borderTop: "1px solid rgba(255, 255, 255, 0.2)"
                    }}>
                      <div style={{ 
                        fontSize: "0.8rem", 
                        fontWeight: "600", 
                        marginBottom: "8px",
                        color: "#7dd3fc"
                      }}>
                        📚 Sources:
                      </div>
                      <ul style={{
                        fontSize: "0.8rem",
                        margin: 0,
                        padding: 0,
                        listStyleType: "none"
                      }}>
                        {message.sources.map((source, index) => (
                          <li key={index} style={{ 
                            marginBottom: "6px", 
                            paddingLeft: "15px", 
                            position: "relative" 
                          }}>
                            <span style={{ 
                              position: "absolute", 
                              left: "0", 
                              top: "2px" 
                            }}>🔗</span>
                            <a
                              href={source.url}
                              target="_blank"
                              rel="noopener noreferrer"
                              style={{
                                color: "#7dd3fc",
                                textDecoration: "none",
                                borderBottom: "1px dotted currentColor",
                                transition: "all 0.3s ease"
                              }}
                              onMouseEnter={(e) => {
                                e.target.style.color = "#38bdf8";
                                e.target.style.borderBottomStyle = "solid";
                              }}
                              onMouseLeave={(e) => {
                                e.target.style.color = "#7dd3fc";
                                e.target.style.borderBottomStyle = "dotted";
                              }}
                            >
                              {source.title || `Source ${index + 1}`}
                            </a>
                          </li>
                        ))}
                      </ul>
                    </div>
                  )}
                  
                  {/* Timestamp */}
                  <div style={{
                    fontSize: "0.65rem",
                    opacity: 0.7,
                    marginTop: "8px",
                    textAlign: "right"
                  }}>
                    {message.timestamp}
                  </div>
                </div>
              </div>
            ))}
            
            {isTyping && (
              <div style={{ display: "flex", justifyContent: "flex-start" }}>
                <div
                  style={{
                    maxWidth: "85%",
                    padding: "15px 20px",
                    borderRadius: "20px 20px 20px 5px",
                    background: "linear-gradient(135deg, #1e293b, #334155)",
                    color: "#e2e8f0",
                    border: "1px solid rgba(255, 255, 255, 0.1)",
                    boxShadow: "0 4px 12px rgba(0, 0, 0, 0.15)",
                    position: "relative",
                    overflow: "hidden"
                  }}
                >
                  <div style={{ display: "flex", alignItems: "center", gap: "8px" }}>
                    <div style={{
                      display: "flex",
                      gap: "4px"
                    }}>
                      <div style={{
                        width: "8px",
                        height: "8px",
                        borderRadius: "50%",
                        background: "#7dd3fc",
                        animation: "bounce 1.5s infinite"
                      }}></div>
                      <div style={{
                        width: "8px",
                        height: "8px",
                        borderRadius: "50%",
                        background: "#7dd3fc",
                        animation: "bounce 1.5s infinite",
                        animationDelay: "0.2s"
                      }}></div>
                      <div style={{
                        width: "8px",
                        height: "8px",
                        borderRadius: "50%",
                        background: "#7dd3fc",
                        animation: "bounce 1.5s infinite",
                        animationDelay: "0.4s"
                      }}></div>
                    </div>
                    <span>Thinking...</span>
                  </div>
                </div>
              </div>
            )}
            <div ref={messagesEndRef} />
          </div>

          {/* Quick Questions */}
          {messages.length <= 2 && (
            <div style={{
              padding: "10px 15px",
              borderBottom: "1px solid rgba(255, 255, 255, 0.1)",
              backgroundColor: "rgba(0, 0, 0, 0.15)"
            }}>
              <div style={{ 
                fontSize: "0.8rem", 
                color: "#94a3b8", 
                marginBottom: "8px",
                fontWeight: "500"
              }}>
                Try asking:
              </div>
              <div style={{ display: "flex", flexWrap: "wrap", gap: "8px" }}>
                {quickQuestions.map((question, index) => (
                  <button
                    key={index}
                    onClick={() => handleQuickQuestion(question)}
                    style={{
                      padding: "6px 12px",
                      background: "rgba(255, 255, 255, 0.1)",
                      border: "1px solid rgba(255, 255, 255, 0.2)",
                      borderRadius: "15px",
                      color: "#cbd5e1",
                      fontSize: "0.75rem",
                      cursor: "pointer",
                      transition: "all 0.2s ease",
                      outline: "none"
                    }}
                    onMouseEnter={(e) => {
                      e.target.style.background = "rgba(0, 119, 255, 0.3)";
                      e.target.style.borderColor = "rgba(0, 212, 255, 0.5)";
                      e.target.style.color = "#e2e8f0";
                    }}
                    onMouseLeave={(e) => {
                      e.target.style.background = "rgba(255, 255, 255, 0.1)";
                      e.target.style.borderColor = "rgba(255, 255, 255, 0.2)";
                      e.target.style.color = "#cbd5e1";
                    }}
                  >
                    {question}
                  </button>
                ))}
              </div>
            </div>
          )}

          {/* Input */}
          <div style={{
            padding: "15px",
            borderTop: "1px solid rgba(255, 255, 255, 0.1)",
            backgroundColor: "rgba(0, 0, 0, 0.2)"
          }}>
            <div style={{ display: "flex", gap: "10px" }}>
              <textarea
                value={input}
                onChange={(e) => setInput(e.target.value)}
                onKeyDown={handleKeyDown}
                placeholder="Ask a question about the textbook..."
                style={{
                  flex: 1,
                  padding: "14px 18px",
                  borderRadius: 20,
                  border: "1px solid rgba(255, 255, 255, 0.2)",
                  background: "rgba(30, 41, 59, 0.7)",
                  color: "#e2e8f0",
                  resize: "none",
                  minHeight: "50px",
                  maxHeight: "120px",
                  fontSize: "0.95rem",
                  outline: "none",
                  transition: "all 0.3s ease"
                }}
                rows={1}
                onFocus={(e) => {
                  e.target.style.borderColor = "rgba(0, 212, 255, 0.5)";
                  e.target.style.boxShadow = "0 0 0 2px rgba(0, 212, 255, 0.2)";
                }}
                onBlur={(e) => {
                  e.target.style.borderColor = "rgba(255, 255, 255, 0.2)";
                  e.target.style.boxShadow = "none";
                }}
              />
              <button
                onClick={sendMessage}
                disabled={loading || !input.trim()}
                style={{
                  padding: "14px 22px",
                  borderRadius: 20,
                  background: input.trim()
                    ? "linear-gradient(135deg, #0077ff, #00d4ff)"
                    : "rgba(255, 255, 255, 0.1)",
                  color: input.trim() ? "#fff" : "#94a3b8",
                  border: "1px solid rgba(0, 212, 255, 0.3)",
                  cursor: input.trim() ? "pointer" : "not-allowed",
                  fontWeight: "600",
                  transition: "all 0.3s ease",
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "center",
                  outline: "none"
                }}
                onMouseEnter={(e) => {
                  if (input.trim()) {
                    e.target.style.background = "linear-gradient(135deg, #00d4ff, #0077ff)";
                    e.target.style.transform = "translateY(-2px)";
                    e.target.style.boxShadow = "0 4px 12px rgba(0, 119, 255, 0.4)";
                  }
                }}
                onMouseLeave={(e) => {
                  if (input.trim()) {
                    e.target.style.background = "linear-gradient(135deg, #0077ff, #00d4ff)";
                    e.target.style.transform = "translateY(0)";
                    e.target.style.boxShadow = "none";
                  }
                }}
              >
                {loading ? (
                  <LoadingSpinner size="small" color="#fff" />
                ) : (
                  <span style={{ display: "flex", alignItems: "center", gap: "6px" }}>
                    Send
                    <span>→</span>
                  </span>
                )}
              </button>
            </div>
            <div style={{
              fontSize: "0.7rem",
              color: "#64748b",
              textAlign: "center",
              marginTop: "10px"
            }}>
              AI Assistant for Robotics Textbook
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default function ChatbotWidget() {
  return (
    <BrowserOnly>
      {() => <ChatbotComponent />}
    </BrowserOnly>
  );
}