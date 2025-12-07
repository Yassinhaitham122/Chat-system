import { useState } from "react";
import { useNavigate } from "react-router-dom";
import type { User } from "../types";
import "./register.css";

type Props = {
  onLogin: (user: User, token: string) => void;
};

export default function Register({ onLogin }: Props) {
  const [username, setUsername] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");

  const navigate = useNavigate();

  const handleSubmit = async (e: any) => {
    e.preventDefault();
    setError("");

    try {
      const res = await fetch("http://127.0.0.1:8000/auth/register", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ username, email, password }),
      });

      const data = await res.json();

      if (!res.ok) throw new Error(data.detail || "Register failed");

      const user: User = {
        id: data.user_id,
        username: data.username,
      };

      localStorage.setItem("token", data.access_token);

      onLogin(user, data.access_token);
      navigate("/chat");

    } catch (err: any) {
      setError(err.message);
    }
  };

  return (
    <div className="register-container">
      <h2>Register</h2>

      <form onSubmit={handleSubmit}>
        <input
          type="text"
          placeholder="Username"
          required
          onChange={(e) => setUsername(e.target.value)}
        />

        <input
          type="email"
          placeholder="Email"
          required
          onChange={(e) => setEmail(e.target.value)}
        />

        <input
          type="password"
          placeholder="Password"
          required
          onChange={(e) => setPassword(e.target.value)}
        />

        {error && <p className="register-error">{error}</p>}

        <button>Register</button>
      </form>
    </div>
  );
}
