import React, { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import api from '../services/api';
import { RiUser3Line, RiSaveLine, RiLockPasswordLine } from 'react-icons/ri';

export default function Profile() {
  const { user, updateUser } = useAuth();
  const [form, setForm]       = useState({ name: '', current_password: '', new_password: '', confirm: '' });
  const [msg, setMsg]         = useState({ type: '', text: '' });
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (user) setForm(f => ({ ...f, name: user.name }));
  }, [user]);

  const handleChange = e => setForm(f => ({ ...f, [e.target.name]: e.target.value }));

  const handleSubmit = async (e) => {
    e.preventDefault();
    setMsg({ type: '', text: '' });
    if (form.new_password && form.new_password !== form.confirm) {
      setMsg({ type: 'danger', text: 'New passwords do not match.' }); return;
    }
    setLoading(true);
    try {
      const payload = { name: form.name };
      if (form.new_password) {
        payload.current_password = form.current_password;
        payload.new_password     = form.new_password;
      }
      const r = await api.put('/api/profile', payload);
      updateUser(r.data.user);
      setMsg({ type: 'success', text: 'Profile updated successfully!' });
      setForm(f => ({ ...f, current_password: '', new_password: '', confirm: '' }));
    } catch (err) {
      setMsg({ type: 'danger', text: err.message });
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="page-main">
      <div className="container-sm" style={{ maxWidth: '560px' }}>
        <div className="page-header">
          <h1 className="page-title"><RiUser3Line style={{ verticalAlign: 'middle' }} /> Profile Settings</h1>
          <p className="page-sub">Manage your account information</p>
        </div>

        <div className="card">
          {/* Avatar */}
          <div className="card-body" style={{ display: 'flex', alignItems: 'center', gap: '1.25rem',
            borderBottom: '1px solid var(--border)', paddingBottom: '1.5rem', marginBottom: '1.5rem' }}>
            <div style={{
              width: '64px', height: '64px', borderRadius: '50%',
              background: 'linear-gradient(135deg, var(--clr-primary-dk), var(--clr-primary))',
              display: 'flex', alignItems: 'center', justifyContent: 'center',
              fontSize: '1.6rem', fontWeight: 800, color: 'var(--txt-inverse)',
              fontFamily: 'var(--font-heading)',
              boxShadow: '0 0 20px hsla(193,100%,50%,0.30)'
            }}>
              {user?.name?.[0]?.toUpperCase()}
            </div>
            <div>
              <p style={{ fontWeight: 700, fontSize: '1.1rem', marginBottom: '0.1rem' }}>{user?.name}</p>
              <p style={{ color: 'var(--txt-muted)', fontSize: '0.9rem' }}>{user?.email}</p>
              {user?.created_at && (
                <p style={{ fontSize: '0.8rem', color: 'var(--txt-muted)', marginTop: '0.2rem' }}>
                  Member since {new Date(user.created_at).toLocaleDateString('en-IN', { dateStyle: 'long' })}
                </p>
              )}
            </div>
          </div>

          <form onSubmit={handleSubmit} id="profile-form" style={{ padding: '0 1.75rem 1.75rem' }}>
            {msg.text && (
              <div className={`alert alert-${msg.type} animate-fadeIn`}>{msg.text}</div>
            )}

            <div className="form-group">
              <label className="form-label" htmlFor="prof-name">Display Name</label>
              <input id="prof-name" className="form-control" type="text" name="name"
                value={form.name} onChange={handleChange} required />
            </div>

            <p style={{ fontWeight: 700, fontSize: '0.88rem', color: 'var(--txt-muted)',
              textTransform: 'uppercase', letterSpacing: '0.05em', margin: '1.5rem 0 1rem',
              display: 'flex', alignItems: 'center', gap: '0.4rem' }}>
              <RiLockPasswordLine /> Change Password (optional)
            </p>

            <div className="form-group">
              <label className="form-label" htmlFor="prof-current">Current Password</label>
              <input id="prof-current" className="form-control" type="password" name="current_password"
                placeholder="Leave blank to keep current" value={form.current_password} onChange={handleChange} />
            </div>

            <div className="form-group">
              <label className="form-label" htmlFor="prof-new">New Password</label>
              <input id="prof-new" className="form-control" type="password" name="new_password"
                placeholder="Min. 6 characters" value={form.new_password} onChange={handleChange} />
            </div>

            <div className="form-group">
              <label className="form-label" htmlFor="prof-confirm">Confirm New Password</label>
              <input id="prof-confirm" className="form-control" type="password" name="confirm"
                placeholder="Repeat new password" value={form.confirm} onChange={handleChange} />
            </div>

            <button id="save-profile-btn" type="submit" className="btn btn-primary"
              style={{ width: '100%' }} disabled={loading}>
              {loading ? <><div className="spinner-sm" /> Saving…</> : <><RiSaveLine /> Save Changes</>}
            </button>
          </form>
        </div>
      </div>
    </main>
  );
}
