import React, { useEffect, useState, useRef } from "react";
import type { Message, User } from "../../types";
import MessageList from "./MessageList";
import MessageInput from "./MessageInput";
import "./Chat.css";
import { useUser } from "./UserContext";

type Conversation = {
  id: number;
  user1_id: number;
  user2_id: number;
  user1?: User;
  user2?: User;
};

type Props = {
  token: string;
};

const Chat: React.FC<Props> = ({ token }) => {
  const { user: currentUser } = useUser();
  const [messages, setMessages] = useState<Message[]>([]);
  const [conversations, setConversations] = useState<Conversation[]>([]);
  const [activeConv, setActiveConv] = useState<Conversation | null>(null);
  const [loading, setLoading] = useState(true);
  const [otherUserId, setOtherUserId] = useState<number | "">("");
  const ws = useRef<WebSocket | null>(null);

  // إذا الـ user لسه مش محمل، نعرض loading
  if (!currentUser) return <div>Loading user data...</div>;

  const createConversation = async () => {
    if (!currentUser) return;

    const user2Id = Number(otherUserId);
    if (!otherUserId || isNaN(user2Id) || user2Id <= 0 || user2Id === currentUser.id) {
      return alert("Enter a valid other user ID");
    }

    const bodyData = {
      user1_id: currentUser.id,
      user2_id: user2Id,
    };

    try {
      const res = await fetch("http://127.0.0.1:8000/conversations/create", {
        method: "POST",
        headers: { Authorization: `Bearer ${token}`, "Content-Type": "application/json" },
        body: JSON.stringify(bodyData),
      });

      if (!res.ok) {
        const errMsg = await res.text();
        console.error("Backend error:", errMsg);
        return alert("Error creating conversation");
      }

      const data: Conversation = await res.json();
      setConversations(prev => (prev.some(c => c.id === data.id) ? prev : [...prev, data]));
      setActiveConv(data);
      setOtherUserId("");
    } catch (err) {
      console.error(err);
      alert("Network error");
    }
  };

  useEffect(() => {
    if (!currentUser?.id) return setLoading(false);

    const loadConversations = async () => {
      setLoading(true);
      try {
        const res = await fetch(`http://127.0.0.1:8000/conversations/user/${currentUser.id}`, {
          headers: { Authorization: `Bearer ${token}` },
        });
        if (!res.ok) return;
        const data: Conversation[] = await res.json();
        if (Array.isArray(data)) {
          setConversations(data);
          if (data.length > 0) setActiveConv(data[0]);
        }
      } catch (err) {
        console.error(err);
      } finally {
        setLoading(false);
      }
    };
    loadConversations();
  }, [currentUser?.id, token]);

  useEffect(() => {
    if (!activeConv?.id) return;
    const loadMessages = async () => {
      try {
        const res = await fetch(`http://127.0.0.1:8000/messages/conversation/${activeConv.id}`, {
          headers: { Authorization: `Bearer ${token}` },
        });
        if (!res.ok) return;
        const msgs = await res.json();
        setMessages(msgs.map((m: any) => ({
          ...m,
          sender: { id: m.sender_id, username: m.sender?.username || `User${m.sender_id}` },
        })));
      } catch (err) {
        console.error(err);
      }
    };
    loadMessages();
  }, [activeConv, token]);

  useEffect(() => {
    if (!activeConv?.id) return;
    ws.current?.close();
    ws.current = new WebSocket(`ws://127.0.0.1:8000/ws/${activeConv.id}?token=${token}`);
    ws.current.onmessage = e => {
      const [username, ...rest] = e.data.split(": ");
      const content = rest.join(": ");
      setMessages(prev => [...prev, { id: Date.now(), sender: { id: 0, username }, content, timestamp: new Date().toISOString() }]);
    };
    ws.current.onopen = () => console.log("Connected WS →", activeConv.id);
    ws.current.onclose = () => console.log("Closed WS →", activeConv.id);
    ws.current.onerror = err => console.error("WS error:", err);
    return () => ws.current?.close();
  }, [activeConv?.id, token]);

  const handleSend = (text: string) => {
    if (!text.trim() || !activeConv) return;
    ws.current?.send(text);
    setMessages(prev => [...prev, { id: Date.now(), sender: { id: currentUser.id, username: currentUser.username }, content: text, timestamp: new Date().toISOString() }]);
  };

  if (loading) return <div>Loading conversations...</div>;

  return (
    <div className="chat-app">
      <div className="sidebar">
        {currentUser && (
          <div className="sidebar-header">
            <input
              type="number"
              placeholder="Other user ID"
              value={otherUserId}
              onChange={e => {
                const val = Number(e.target.value);
                setOtherUserId(!e.target.value || isNaN(val) || val <= 0 ? "" : val);
              }}
            />
            <button onClick={createConversation} disabled={!currentUser}>+</button>
          </div>
        )}
        <div className="conversation-list">
          {conversations.map(conv => {
            const other = conv.user1_id === currentUser.id ? conv.user2 : conv.user1;
            return (
              <div
                key={conv.id}
                className={`conversation-item ${activeConv?.id === conv.id ? "active" : ""}`}
                onClick={() => setActiveConv(conv)}
              >
                {other?.username || `User${conv.user1_id === currentUser.id ? conv.user2_id : conv.user1_id}`}
              </div>
            );
          })}
        </div>
      </div>
      <div className="chat-area">
        <MessageList messages={messages} currentUser={currentUser} />
        <MessageInput onSend={handleSend} />
      </div>
    </div>
  );
};

export default Chat;
