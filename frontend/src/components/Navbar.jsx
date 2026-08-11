import React from 'react';
import { Link, NavLink, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { useTheme } from '../context/ThemeContext';
import {
  RiShieldCheckLine, RiSunLine, RiMoonLine, RiUser3Line,
  RiLogoutBoxLine, RiDashboardLine, RiHistoryLine, RiScanLine,
  RiMenu3Line
} from 'react-icons/ri';

export default function Navbar() {
  const { user, logout } = useAuth();
  const { theme, toggleTheme } = useTheme();
  const navigate = useNavigate();
  const [menuOpen, setMenuOpen] = React.useState(false);

  const handleLogout = () => {
    logout();
    navigate('/');
  };

  return (
    <nav className="navbar">
      <div className="navbar-inner">
        {/* Brand */}
        <Link to="/" className="navbar-brand">
          <div className="brand-icon">🛡️</div>
          <span className="brand-text">Deep<span className="brand-ai">Shield</span> AI</span>
        </Link>

        {/* Nav Links */}
        <ul className="navbar-nav">
          <li><NavLink to="/">Home</NavLink></li>
          {user && (
            <>
              <li><NavLink to="/dashboard"><RiDashboardLine /> Dashboard</NavLink></li>
              <li><NavLink to="/detector"><RiScanLine /> Detect</NavLink></li>
              <li><NavLink to="/history"><RiHistoryLine /> History</NavLink></li>
            </>
          )}
          <li><NavLink to="/about">About</NavLink></li>
        </ul>

        {/* Actions */}
        <div className="navbar-actions">
          <button
            id="theme-toggle"
            className="theme-toggle"
            onClick={toggleTheme}
            title={`Switch to ${theme === 'dark' ? 'light' : 'dark'} mode`}
          >
            {theme === 'dark' ? <RiSunLine /> : <RiMoonLine />}
          </button>

          {user ? (
            <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
              <Link to="/profile" className="btn btn-ghost btn-sm" id="nav-profile">
                <RiUser3Line /> {user.name.split(' ')[0]}
              </Link>
              <button
                className="btn btn-sm"
                onClick={handleLogout}
                id="nav-logout"
                style={{ background: 'hsla(348,100%,60%,0.12)', color: 'var(--clr-danger)', border: '1px solid hsla(348,100%,60%,0.25)' }}
              >
                <RiLogoutBoxLine />
              </button>
            </div>
          ) : (
            <div style={{ display: 'flex', gap: '0.5rem' }}>
              <Link to="/login"    className="btn btn-ghost btn-sm" id="nav-login">Login</Link>
              <Link to="/register" className="btn btn-primary btn-sm" id="nav-register">Sign Up</Link>
            </div>
          )}
        </div>
      </div>
    </nav>
  );
}
