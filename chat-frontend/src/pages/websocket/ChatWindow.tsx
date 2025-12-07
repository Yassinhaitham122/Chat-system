import MessageList from "./MessageList";
import MessageInput from "./MessageInput";
import type { Message, User } from "../../types";
import "./ChatWindow.css";

type Props = {
  messages: Message[];
  onSend: (text: string) => void;
  currentUser: User;
};

export default function ChatWindow({ messages, onSend }: Props) {
  return (
    <div className="chat-window">
      <MessageList messages={messages} currentUser={messages.length > 0 ? messages[0].sender : {id:0, username:""}} />
      <MessageInput onSend={onSend} />
    </div>
  );
}
