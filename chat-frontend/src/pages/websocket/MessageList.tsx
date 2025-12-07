import React from "react";
import type { Message, User } from "../../types";
import "./MessageList.css";

type Props = {
  messages: Message[];
  currentUser: User;
};

const MessageList: React.FC<Props> = ({ messages, currentUser }) => {
  return (
    <div className="message-list">
      {messages.map((msg) => (
        <div
          key={msg.id}
          className={`message ${
            msg.sender.id === currentUser.id ? "mine" : "other"
          }`}
        >
          <strong>{msg.sender.username}:</strong> {msg.content}
        </div>
      ))}
    </div>
  );
};

export default MessageList;
