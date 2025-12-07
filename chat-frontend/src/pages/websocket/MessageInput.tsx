import React, { useState } from "react";
import type { FormEvent } from "react";
import "./MessageInput.css";

type Props = {
  onSend: (message: string) => void;
};

const MessageInput: React.FC<Props> = ({ onSend }) => {
  const [message, setMessage] = useState("");

  const handleSubmit = (e: FormEvent) => {
    e.preventDefault();
    if (message.trim() === "") return;
    onSend(message);
    setMessage("");
  };

  return (
    <form className="message-input" onSubmit={handleSubmit}> {/* #1 */}
      <input
        type="text"
        value={message}
        onChange={(e) => setMessage(e.target.value)}
        placeholder="Type a message..."
      />
      <button type="submit">Send</button>
    </form> /* #1 */
  );
};

export default MessageInput;
