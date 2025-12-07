import { useLocation, Link } from "react-router-dom";
import Login from "./Login";
import Register from "./Register";
import type { User } from "../types";
import "./auth.css";

type Props = {
  onLogin: (user: User, token: string) => void;
};

export default function Auth({ onLogin }: Props) {
  const location = useLocation();
  const isLogin = location.pathname.includes("login");

  return (
    <div className="auth-container">
      <div className="auth-toggle">
        <Link
          to="/auth/login"
          className={`auth-toggle-btn ${isLogin ? "active" : ""}`}
        >
          Login
        </Link>

        <Link
          to="/auth/register"
          className={`auth-toggle-btn ${!isLogin ? "active" : ""}`}
        >
          Register
        </Link>
      </div>

      <div className="auth-box">
        {isLogin ? (
          <Login onLogin={onLogin} />
        ) : (
          <Register onLogin={onLogin} />
        )}
      </div>
    </div>
  );
}
