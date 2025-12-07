export type User = {
  id: number;
  username: string;
};

export type Message = {
  id: number;
  content: string;
  sender: User;
  timestamp: string;
};
