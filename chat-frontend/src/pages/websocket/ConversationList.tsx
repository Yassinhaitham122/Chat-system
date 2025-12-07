import React from "react";
import "./ConversationList.css";

type Conversation = {
  id: number;
  name: string;
  lastMessage?: string;
};

type Props = {
  conversations: Conversation[];
  activeId: number | null;
  onSelect: (id: number) => void;
};

export default function ConversationList({ conversations, activeId, onSelect }: Props) {
  return (
    <div className="conversation-list">
      {conversations.map((c) => (
        <div
          key={c.id}
          className={`conversation-item ${activeId === c.id ? "active" : ""}`}
          onClick={() => onSelect(c.id)}
        >
          <strong>{c.name}</strong>
          <p className="last-message">{c.lastMessage || ""}</p>
        </div>
      ))}
    </div>
  );
}
