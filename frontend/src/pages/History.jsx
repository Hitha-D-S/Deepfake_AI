import React, { useState, useEffect } from 'react';
import api from '../services/api';
import HistoryTable from '../components/HistoryTable';
import { RiHistoryLine, RiRefreshLine } from 'react-icons/ri';

export default function History() {
  const [records, setRecords] = useState([]);
  const [total, setTotal]     = useState(0);
  const [page, setPage]       = useState(1);
  const [pages, setPages]     = useState(1);
  const [loading, setLoading] = useState(true);
  const [filter, setFilter]   = useState('all');   // all | FAKE | REAL

  const load = (p = 1) => {
    setLoading(true);
    api.get(`/api/history?page=${p}&per_page=15`)
      .then(r => {
        setRecords(r.data.history);
        setTotal(r.data.total);
        setPage(r.data.page);
        setPages(r.data.pages);
      })
      .catch(console.error)
      .finally(() => setLoading(false));
  };

  useEffect(() => { load(1); }, []);

  const handleDelete = (id) => setRecords(rs => rs.filter(r => r.id !== id));

  const filtered = records.filter(r => {
    if (filter === 'all') return true;
    return r.verdict === filter;
  });

  return (
    <main className="page-main">
      <div className="container">
        <div className="page-header flex-between" style={{ flexWrap: 'wrap', gap: '1rem' }}>
          <div>
            <h1 className="page-title">
              <RiHistoryLine style={{ verticalAlign: 'middle' }} /> Detection History
            </h1>
            <p className="page-sub">{total} total scan{total !== 1 ? 's' : ''}</p>
          </div>
          <button id="refresh-history" className="btn btn-ghost btn-sm" onClick={() => load(page)}>
            <RiRefreshLine /> Refresh
          </button>
        </div>

        {/* Filter chips */}
        <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap', marginBottom: '1.5rem' }}>
          {[
            { key: 'all',  label: '🗂 All Images' },
            { key: 'FAKE', label: '⚠ Deepfakes'  },
            { key: 'REAL', label: '✓ Authentic'   },
            { key: 'DOCUMENT', label: '📄 Documents' },
          ].map(f => (
            <button
              key={f.key}
              id={`filter-${f.key}`}
              className={`btn btn-sm ${filter === f.key ? 'btn-primary' : 'btn-ghost'}`}
              onClick={() => setFilter(f.key)}
            >
              {f.label}
            </button>
          ))}
        </div>

        {loading
          ? <div className="flex-center" style={{ padding: '4rem' }}><div className="spinner" /></div>
          : <HistoryTable records={filtered} onDelete={handleDelete} />
        }

        {/* Pagination */}
        {pages > 1 && (
          <div className="flex-center mt-4" style={{ gap: '0.5rem' }}>
            <button className="btn btn-ghost btn-sm" disabled={page <= 1}
              onClick={() => load(page - 1)}>← Prev</button>
            <span style={{ color: 'var(--txt-muted)', fontSize: '0.9rem' }}>
              Page {page} of {pages}
            </span>
            <button className="btn btn-ghost btn-sm" disabled={page >= pages}
              onClick={() => load(page + 1)}>Next →</button>
          </div>
        )}
      </div>
    </main>
  );
}
