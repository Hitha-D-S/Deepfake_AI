import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { RiShieldCheckLine, RiMailLine, RiLockPasswordLine, RiUser3Line, RiEyeLine, RiEyeOffLine } from 'react-icons/ri';

export default function Register() {
  const { register } = useAuth();
  const navigate     = useNavigate();
  const [form, setForm]     = useState({ name: '', email: '', password: '', confirm: '' });
  const [error, setError]   = useState('');
  const [loading, setLoading] = useState(false);
  const [showPwd, setShowPwd] = useState(false);

  const handleChange = e => setForm(f => ({ ...f, [e.target.name]: e.target.value }));

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    if (form.password !== form.confirm) { setError('Passwords do not match.'); return; }
    if (form.password.length < 6)       { setError('Password must be at least 6 characters.'); return; }
    setLoading(true);
    try {
      await register(form.name.trim(), form.email.trim(), form.password);
      navigate('/dashboard');
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="page-main flex-center">
      <div style={{ maxWidth: '460px', width: '100%', padding: '0 1rem' }}>
        <div className="card-glass card animate-scaleIn" style={{ padding: '2.5rem' }}>
          <div className="text-center mb-4">
            <div style={{
              width: '58px', height: '58px', borderRadius: '16px',
              background: 'linear-gradient(135deg, var(--clr-primary-dk), var(--clr-primary))',
              display: 'flex', alignItems: 'center', justifyContent: 'center',
              fontSize: '1.7rem', margin: '0 auto 1rem',
              boxShadow: '0 0 24px hsla(193,100%,50%,0.35)'
            }}>🛡️</div>
            <h1 style={{ fontSize: '1.7rem', marginBottom: '0.35rem' }}>Create Account</h1>
            <p style={{ color: 'var(--txt-secondary)', fontSize: '0.95rem' }}>
              Join DeepShield AI — it's completely free
            </p>
          </div>

          {error && <div className="alert alert-danger animate-fadeIn">{error}</div>}

          <form onSubmit={handleSubmit} id="register-form">
            <div className="form-group">
              <label className="form-label" htmlFor="reg-name">Full Name</label>
              <div style={{ position: 'relative' }}>
                <RiUser3Line style={{ position:'absolute', left:'0.9rem', top:'50%', transform:'translateY(-50%)', color:'var(--txt-muted)', fontSize:'1.1rem' }} />
                <input id="reg-name" className="form-control" type="text" name="name"
                  placeholder="Your full name" value={form.name} onChange={handleChange}
                  style={{ paddingLeft: '2.5rem' }} required autoComplete="name" />
              </div>
            </div>

            <div className="form-group">
              <label className="form-label" htmlFor="reg-email">Email Address</label>
              <div style={{ position: 'relative' }}>
                <RiMailLine style={{ position:'absolute', left:'0.9rem', top:'50%', transform:'translateY(-50%)', color:'var(--txt-muted)', fontSize:'1.1rem' }} />
                <input id="reg-email" className="form-control" type="email" name="email"
                  placeholder="you@example.com" value={form.email} onChange={handleChange}
                  style={{ paddingLeft: '2.5rem' }} required autoComplete="email" />
              </div>
            </div>

            <div className="form-group">
              <label className="form-label" htmlFor="reg-password">Password</label>
              <div style={{ position: 'relative' }}>
                <RiLockPasswordLine style={{ position:'absolute', left:'0.9rem', top:'50%', transform:'translateY(-50%)', color:'var(--txt-muted)', fontSize:'1.1rem' }} />
                <input id="reg-password" className="form-control" type={showPwd ? 'text' : 'password'}
                  name="password" placeholder="Min. 6 characters" value={form.password}
                  onChange={handleChange} style={{ paddingLeft: '2.5rem', paddingRight: '2.5rem' }}
                  required autoComplete="new-password" />
                <button type="button" onClick={() => setShowPwd(v => !v)}
                  style={{ position:'absolute', right:'0.9rem', top:'50%', transform:'translateY(-50%)', background:'none', border:'none', color:'var(--txt-muted)', cursor:'pointer', fontSize:'1.1rem' }}>
                  {showPwd ? <RiEyeOffLine /> : <RiEyeLine />}
                </button>
              </div>
            </div>

            <div className="form-group">
              <label className="form-label" htmlFor="reg-confirm">Confirm Password</label>
              <div style={{ position: 'relative' }}>
                <RiLockPasswordLine style={{ position:'absolute', left:'0.9rem', top:'50%', transform:'translateY(-50%)', color:'var(--txt-muted)', fontSize:'1.1rem' }} />
                <input id="reg-confirm" className="form-control" type="password"
                  name="confirm" placeholder="Repeat password" value={form.confirm}
                  onChange={handleChange} style={{ paddingLeft: '2.5rem' }}
                  required autoComplete="new-password" />
              </div>
            </div>

            <button id="register-submit" type="submit" className="btn btn-primary"
              style={{ width: '100%', marginTop: '0.5rem' }} disabled={loading}>
              {loading
                ? <><div className="spinner-sm" /> Creating account…</>
                : <><RiShieldCheckLine /> Create Account</>}
            </button>
          </form>

          <p className="text-center mt-3" style={{ color: 'var(--txt-secondary)', fontSize: '0.92rem' }}>
            Already have an account?{' '}
            <Link to="/login" style={{ color: 'var(--clr-primary)', fontWeight: 600 }}>Sign in</Link>
          </p>
        </div>
      </div>
    </main>
  );
}
