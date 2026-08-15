"use client";

import { useState, useCallback } from "react";
import MessageList, { ChatMessage } from "./MessageList";
import TaskStatus from "./TaskStatus";

const API_BASE = process.env.NEXT_PUBLIC_ROSE_API_URL || "http://localhost:8000";

export default function ChatInterface() {
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [input, setInput] = useState("");
  const [status, setStatus] = useState<string>("idle");
  const [sessionId] = useState<string>(() => crypto.randomUUID());

  const sendMessage = useCallback(async () => {
    if (!input.trim()) return;

    const userMessage: ChatMessage = { role: "user", content: input };
    setMessages((prev) => [...prev, userMessage]);
    setInput("");
    setStatus("running");

    try {
      const response = await fetch(`${API_BASE}/chat`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: userMessage.content, session_id: sessionId }),
      });
      const data = await response.json();
      setMessages((prev) => [
        ...prev,
        { role: "assistant", content: data.response, confidence: data.confidence, sources: data.sources },
      ]);
      setStatus(data.status || "done");
    } catch (err) {
      setMessages((prev) => [
        ...prev,
        { role: "assistant", content: `Error contacting ROSE: ${(err as Error).message}` },
      ]);
      setStatus("failed");
    }
  }, [input, sessionId]);

  return (
    <div className="chat-interface">
      <h1>ROSE</h1>
      <TaskStatus status={status} />
      <MessageList messages={messages} />
      <div className="chat-input-row">
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && sendMessage()}
          placeholder="Ask ROSE anything..."
        />
        <button onClick={sendMessage}>Send</button>
      </div>
    </div>
  );
}
