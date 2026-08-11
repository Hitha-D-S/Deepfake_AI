import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { RiShieldCheckLine, RiMailLine, RiLockPasswordLine, RiEyeLine, RiEyeOffLine } from 'react-icons/ri';

export default function Login() {
  const { login }  = useAuth();
  const navigate   = useNavigate();
  const [form, setForm]     = useState({ email: '', password: '' });
  const [error, setError]   = useState('');
  const [loading, setLoading] = useState(false);
  const [showPwd, setShowPwd] = useState(false);

  const handleChange = e => setForm(f => ({ ...f, [e.target.name]: e.target.value }));

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);
    try {
      await login(form.email, form.password);
      navigate('/dashboard');
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="page-main flex-center" style={{ background: 'var(--bg-body)' }}>
      <div className="container-sm" style={{ maxWidth: '440px', width: '100%' }}>
        <div className="card-glass card animate-scaleIn" style={{ padding: '2.5rem' }}>
          {/* Header */}
          <div className="text-center mb-4">
            <div style={{
              width: '58px', height: '58px', borderRadius: '16px',
              background: 'linear-gradient(135deg, var(--clr-primary-dk), var(--clr-primary))',
              display: 'flex', alignItems: 'center', justifyContent: 'center',
              fontSize: '1.7rem', margin: '0 auto 1rem',
              boxShadow: '0 0 24px hsla(193,100%,50%,0.35)'
            }}>🛡️</div>
            <h1 style={{ fontSize: '1.7rem', marginBottom: '0.35rem' }}>Welcome back</h1>
            <p style={{ color: 'var(--txt-secondary)', fontSize: '0.95rem' }}>
              Sign in to your DeepShield account
            </p>
          </div>

          {error && <div className="alert alert-danger animate-fadeIn">{error}</div>}

          <form onSubmit={handleSubmit} id="login-form">
            <div className="form-group">
              <label className="form-label" htmlFor="login-email">Email Address</label>
              <div style={{ position: 'relative' }}>
                <RiMailLine style={{
                  position: 'absolute', left: '0.9rem', top: '50%', transform: 'translateY(-50%)',
                  color: 'var(--txt-muted)', fontSize: '1.1rem'
                }} />
                <input
                  id="login-email"
                  className="form-control"
                  type="email"
                  name="email"
                  placeholder="you@example.com"
                  value={form.email}
                  onChange={handleChange}
                  style={{ paddingLeft: '2.5rem' }}
                  required
                  autoComplete="email"
                />
              </div>
            </div>

            <div className="form-group">
              <label className="form-label" htmlFor="login-password">Password</label>
              <div style={{ position: 'relative' }}>
                <RiLockPasswordLine style={{
                  position: 'absolute', left: '0.9rem', top: '50%', transform: 'translateY(-50%)',
                  color: 'var(--txt-muted)', fontSize: '1.1rem'
                }} />
                <input
                  id="login-password"
                  className="form-control"
                  type={showPwd ? 'text' : 'password'}
                  name="password"
                  placeholder="Your password"
                  value={form.password}
                  onChange={handleChange}
                  style={{ paddingLeft: '2.5rem', paddingRight: '2.5rem' }}
                  required
                  autoComplete="current-password"
                />
                <button
                  type="button"
                  onClick={() => setShowPwd(v => !v)}
                  style={{
                    position: 'absolute', right: '0.9rem', top: '50%', transform: 'translateY(-50%)',
                    background: 'none', border: 'none', color: 'var(--txt-muted)', cursor: 'pointer', fontSize: '1.1rem'
                  }}
                >
                  {showPwd ? <RiEyeOffLine /> : <RiEyeLine />}
                </button>
              </div>
            </div>

            <button
              id="login-submit"
              type="submit"
              className="btn btn-primary"
              style={{ width: '100%', marginTop: '0.5rem' }}
              disabled={loading}
            >
              {loading ? <><div className="spinner-sm" /> Signing in…</> : <><RiShieldCheckLine /> Sign In</>}
            </button>
          </form>

          <p className="text-center mt-3" style={{ color: 'var(--txt-secondary)', fontSize: '0.92rem' }}>
            Don't have an account?{' '}
            <Link to="/register" style={{ color: 'var(--clr-primary)', fontWeight: 600 }}>Create one free</Link>
          </p>
        </div>
      </div>
    </main>
  );
}
