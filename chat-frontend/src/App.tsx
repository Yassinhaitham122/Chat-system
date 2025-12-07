import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";
import { useState } from "react";
import { UserProvider, useUser } from "./pages/websocket/UserContext";
import Auth from "./pages/Auth";
import Chat from "./pages/websocket/Chat";
import type { User } from "./types";

function AppRoutes() {
  const [token, setToken] = useState("");
  const { user, setUser } = useUser();

  const handleLogin = (u: User, t: string) => {
    setUser(u);      // ← أهم خطوة
    setToken(t);
  };

  return (
    <Routes>
      <Route path="/auth/*" element={<Auth onLogin={handleLogin} />} />

      <Route
        path="/chat"
        element={
          user && token ? <Chat token={token} /> : <Navigate to="/auth" replace />
        }
      />

      <Route path="*" element={<Navigate to="/auth" replace />} />
    </Routes>
  );
}

export default function App() {
  return (
    <UserProvider>
      <BrowserRouter>
        <AppRoutes />
      </BrowserRouter>
    </UserProvider>
  );
}
