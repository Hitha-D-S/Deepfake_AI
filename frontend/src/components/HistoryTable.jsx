import React from 'react';
import { Link } from 'react-router-dom';
import { RiImageLine, RiDeleteBin7Line, RiFilePdfLine, RiEyeLine } from 'react-icons/ri';
import api from '../services/api';

function MediaIcon() {
  return <RiImageLine className="media-type-image" />;
}

function VerdictBadge({ verdict }) {
  if (verdict === 'DOCUMENT') {
    return (
      <span className="badge badge-primary">
        📄 DOCUMENT
      </span>
    );
  }
  return (
    <span className={`badge ${verdict === 'FAKE' ? 'badge-danger' : 'badge-success'}`}>
      {verdict === 'FAKE' ? '⚠ FAKE' : '✓ REAL'}
    </span>
  );
}

function formatDate(iso) {
  if (!iso) return '—';
  return new Date(iso).toLocaleString('en-IN', { dateStyle: 'medium', timeStyle: 'short' });
}

export default function HistoryTable({ records, onDelete, onRefresh }) {
  const handleDelete = async (id) => {
    if (!window.confirm('Delete this detection record?')) return;
    try {
      await api.delete(`/api/history/${id}`);
      onDelete?.(id);
    } catch (e) {
      alert(e.message);
    }
  };

  const handleDownload = (id) => {
    const token = localStorage.getItem('ds_token');
    const url   = `/api/report/${id}`;
    const a = document.createElement('a');
    a.href = url;
    a.setAttribute('download', `deepshield_report_${id}.pdf`);
    // Add auth via fetch
    fetch(url, { headers: { Authorization: `Bearer ${token}` } })
      .then(r => r.blob())
      .then(blob => {
        const blobUrl = URL.createObjectURL(blob);
        a.href = blobUrl;
        a.click();
        URL.revokeObjectURL(blobUrl);
      });
  };

  if (!records?.length) {
    return (
      <div className="empty-state">
        <div className="empty-icon">🔍</div>
        <h3>No detections yet</h3>
        <p>Upload a file to run your first deepfake analysis.</p>
      </div>
    );
  }

  return (
    <div className="table-wrap">
      <table>
        <thead>
          <tr>
            <th>#</th>
            <th>Type</th>
            <th>Filename</th>
            <th>Verdict</th>
            <th>Confidence</th>
            <th>Date</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          {records.map((r, i) => (
            <tr key={r.id} className="animate-fadeIn">
              <td style={{ color: 'var(--txt-muted)', fontSize: '0.82rem' }}>{r.id}</td>
              <td><MediaIcon /></td>
              <td style={{ maxWidth: '260px', overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}
                  title={r.original_name}>
                {r.original_name}
              </td>
              <td><VerdictBadge verdict={r.verdict} /></td>
              <td>
                <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                  <div className="conf-track" style={{ width: '60px', height: '6px' }}>
                     <div
                      className={`conf-fill ${r.verdict === 'DOCUMENT' ? 'conf-cyan' : r.verdict === 'FAKE' ? 'conf-red' : 'conf-green'}`}
                      style={{ width: `${r.confidence}%` }}
                    />
                  </div>
                  <span style={{ fontSize: '0.88rem', fontWeight: 700 }}>{r.confidence?.toFixed(1)}%</span>
                </div>
              </td>
              <td style={{ fontSize: '0.84rem', color: 'var(--txt-muted)', whiteSpace: 'nowrap' }}>
                {formatDate(r.timestamp)}
              </td>
              <td>
                <div style={{ display: 'flex', gap: '0.4rem' }}>
                  <Link
                    to={`/result/${r.id}`}
                    className="btn btn-ghost btn-sm"
                    title="View details"
                    id={`view-record-${r.id}`}
                  >
                    <RiEyeLine />
                  </Link>
                  <button
                    className="btn btn-ghost btn-sm"
                    onClick={() => handleDownload(r.id)}
                    title="Download PDF"
                    id={`download-report-${r.id}`}
                  >
                    <RiFilePdfLine style={{ color: 'var(--clr-warning)' }} />
                  </button>
                  <button
                    className="btn btn-ghost btn-sm"
                    onClick={() => handleDelete(r.id)}
                    title="Delete"
                    id={`delete-record-${r.id}`}
                  >
                    <RiDeleteBin7Line style={{ color: 'var(--clr-danger)' }} />
                  </button>
                </div>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
