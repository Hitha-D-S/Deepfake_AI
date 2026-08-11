import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import api from '../services/api';
import {
  RiScanLine, RiHistoryLine, RiArrowRightLine, RiImageLine
} from 'react-icons/ri';

function StatBox({ icon, label, value, color }) {
  return (
    <div className="stat-card">
      <div className="stat-icon" style={{ background: `${color}20`, color, fontSize: '1.5rem' }}>{icon}</div>
      <div>
        <div className="stat-value" style={{ color }}>{value}</div>
        <div className="stat-label">{label}</div>
      </div>
    </div>
  );
}

function formatDate(iso) {
  if (!iso) return '—';
  return new Date(iso).toLocaleString('en-IN', { dateStyle: 'short', timeStyle: 'short' });
}

export default function Dashboard() {
  const { user }            = useAuth();
  const [stats, setStats]   = useState(null);
  const [recent, setRecent] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    Promise.all([
      api.get('/api/stats'),
      api.get('/api/history?per_page=5'),
    ])
      .then(([s, h]) => {
        setStats(s.data);
        setRecent(h.data.history);
      })
      .catch(console.error)
      .finally(() => setLoading(false));
  }, []);

  if (loading) return (
    <main className="page-main flex-center"><div className="spinner" /></main>
  );

  return (
    <main className="page-main">
      <div className="container">
        {/* Header */}
        <div className="page-header flex-between" style={{ flexWrap: 'wrap', gap: '1rem' }}>
          <div>
            <h1 className="page-title">
              Welcome back, <span className="gradient-text">{user?.name?.split(' ')[0]}</span> 👋
            </h1>
            <p className="page-sub">Your deepfake image detection overview</p>
          </div>
          <Link to="/detector" className="btn btn-primary" id="dashboard-detect-btn">
            <RiScanLine /> New Scan
          </Link>
        </div>

        {/* Stats */}
        <div className="grid-4 mb-4">
          <StatBox icon="🖼️" label="Total Images Scanned" value={stats?.total ?? 0}           color="var(--clr-primary)" />
          <StatBox icon="⚠️" label="Deepfakes Detected"   value={stats?.fake  ?? 0}           color="var(--clr-danger)"  />
          <StatBox icon="✅" label="Authentic Images"      value={stats?.real  ?? 0}           color="var(--clr-success)" />
          <StatBox icon="📄" label="Documents Identified"   value={stats?.documents ?? 0}       color="var(--clr-accent)"  />
        </div>

        {/* Avg confidence */}
        {stats?.avg_confidence > 0 && (
          <div className="card mb-4" style={{ padding: '1.25rem 1.75rem' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
              <span style={{ fontSize: '1.5rem' }}>📈</span>
              <div>
                <p style={{ fontWeight: 700, marginBottom: '0.1rem' }}>
                  Average Confidence: <span className="gradient-text">{stats.avg_confidence}%</span>
                </p>
                <p style={{ color: 'var(--txt-muted)', fontSize: '0.85rem' }}>
                  Across all {stats.total} detection{stats.total !== 1 ? 's' : ''}
                </p>
              </div>
            </div>
          </div>
        )}

        {/* Recent History */}
        <div className="card">
          <div className="card-header flex-between">
            <span><RiHistoryLine /> Recent Detections</span>
            <Link to="/history" className="btn btn-ghost btn-sm">
              View All <RiArrowRightLine />
            </Link>
          </div>
          {recent.length === 0 ? (
            <div className="empty-state" style={{ padding: '3rem' }}>
              <div className="empty-icon">🖼️</div>
              <h3>No images scanned yet</h3>
              <p>Upload your first image to run a deepfake analysis.</p>
              <Link to="/detector" className="btn btn-primary btn-sm mt-2" id="empty-detect-btn">
                <RiScanLine /> Start Detecting
              </Link>
            </div>
          ) : (
            <div style={{ overflowX: 'auto' }}>
              <table style={{ width: '100%', borderCollapse: 'collapse', fontSize: '0.92rem' }}>
                <thead>
                  <tr>
                    {['Image', 'Filename', 'Verdict', 'Confidence', 'Date', ''].map(h => (
                      <th key={h} style={{
                        padding: '0.8rem 1.25rem', textAlign: 'left',
                        background: 'var(--bg-surface-2)', color: 'var(--txt-muted)',
                        fontWeight: 700, fontSize: '0.76rem',
                        textTransform: 'uppercase', letterSpacing: '0.06em'
                      }}>{h}</th>
                    ))}
                  </tr>
                </thead>
                <tbody>
                  {recent.map(r => (
                    <tr key={r.id} style={{ borderTop: '1px solid var(--border)' }}>
                      <td style={{ padding: '0.9rem 1.25rem', fontSize: '1.2rem' }}>
                        <RiImageLine className="media-type-image" />
                      </td>
                      <td style={{
                        padding: '0.9rem 1.25rem', maxWidth: '200px',
                        overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap'
                      }}>{r.original_name}</td>
                      <td style={{ padding: '0.9rem 1.25rem' }}>
                        <span className={`badge ${r.verdict === 'DOCUMENT' ? 'badge-primary' : r.verdict === 'FAKE' ? 'badge-danger' : 'badge-success'}`}>
                          {r.verdict === 'DOCUMENT' ? '📄 DOCUMENT' : r.verdict === 'FAKE' ? '⚠ FAKE' : '✓ REAL'}
                        </span>
                      </td>
                      <td style={{ padding: '0.9rem 1.25rem', fontWeight: 700 }}>
                        {r.confidence?.toFixed(1)}%
                      </td>
                      <td style={{ padding: '0.9rem 1.25rem', color: 'var(--txt-muted)', fontSize: '0.84rem' }}>
                        {formatDate(r.timestamp)}
                      </td>
                      <td style={{ padding: '0.9rem 1.25rem' }}>
                        <Link to={`/result/${r.id}`} className="btn btn-ghost btn-sm" id={`dash-view-${r.id}`}>
                          View
                        </Link>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
      </div>
    </main>
  );
}
