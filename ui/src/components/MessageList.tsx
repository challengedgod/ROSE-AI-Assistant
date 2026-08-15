export interface ChatMessage {
  role: "user" | "assistant";
  content: string;
  confidence?: number;
  sources?: { title?: string; url?: string }[];
}

interface MessageListProps {
  messages: ChatMessage[];
}

export default function MessageList({ messages }: MessageListProps) {
  return (
    <div className="message-list">
      {messages.map((msg, idx) => (
        <div key={idx} className={`message message-${msg.role}`}>
          <div className="message-role">{msg.role === "user" ? "You" : "ROSE"}</div>
          <div className="message-content">{msg.content}</div>
          {msg.confidence !== undefined && (
            <div className="message-confidence">Confidence: {(msg.confidence * 100).toFixed(0)}%</div>
          )}
          {msg.sources && msg.sources.length > 0 && (
            <ul className="message-sources">
              {msg.sources.map((s, i) => (
                <li key={i}>
                  <a href={s.url} target="_blank" rel="noreferrer">
                    {s.title || s.url}
                  </a>
                </li>
              ))}
            </ul>
          )}
        </div>
      ))}
    </div>
  );
}
