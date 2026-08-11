import React, { useState, useEffect } from 'react';
import { useParams, useNavigate, Link } from 'react-router-dom';
import api from '../services/api';
import ResultCard from '../components/ResultCard';
import { RiArrowLeftLine, RiDeleteBin7Line } from 'react-icons/ri';

export default function ResultDetail() {
  const { id }               = useParams();
  const navigate             = useNavigate();
  const [record, setRecord]  = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError]    = useState('');

  useEffect(() => {
    api.get(`/api/history/${id}`)
      .then(r => setRecord(r.data))
      .catch(e => setError(e.message))
      .finally(() => setLoading(false));
  }, [id]);

  const handleDelete = async () => {
    if (!window.confirm('Delete this record permanently?')) return;
    try {
      await api.delete(`/api/history/${id}`);
      navigate('/history');
    } catch (e) {
      alert(e.message);
    }
  };

  if (loading) return <main className="page-main flex-center"><div className="spinner" /></main>;

  if (error) return (
    <main className="page-main flex-center">
      <div className="text-center">
        <div style={{ fontSize: '3rem', marginBottom: '1rem' }}>⚠️</div>
        <h2 style={{ marginBottom: '0.5rem' }}>Record Not Found</h2>
        <p style={{ color: 'var(--txt-muted)', marginBottom: '1.5rem' }}>{error}</p>
        <Link to="/history" className="btn btn-primary">← Back to History</Link>
      </div>
    </main>
  );

  if (!record) return null;

  // Reconstruct result shape from record
  const result = {
    id:               record.id,
    verdict:          record.verdict,
    confidence:       record.confidence,
    fake_probability: record.details?.fake_probability ?? 0,
    media_type:       record.media_type,
    original_name:    record.original_name,
    analysis:         record.details?.analysis ?? {},
    summary:          record.details?.summary  ?? {},
    frames_analysed:  record.details?.frames_analysed,
    duration_sec:     record.details?.duration_sec,
    sample_rate:      record.details?.sample_rate,
    timestamp:        record.timestamp,
  };

  return (
    <main className="page-main">
      <div className="container-sm">
        <div className="flex-between mb-4" style={{ flexWrap: 'wrap', gap: '1rem' }}>
          <Link to="/history" className="btn btn-ghost btn-sm">
            <RiArrowLeftLine /> Back to History
          </Link>
          <div style={{ display: 'flex', gap: '0.5rem' }}>
            <span style={{ color: 'var(--txt-muted)', fontSize: '0.84rem', alignSelf: 'center' }}>
              {record.timestamp
                ? new Date(record.timestamp).toLocaleString('en-IN', { dateStyle: 'medium', timeStyle: 'short' })
                : ''}
            </span>
            <button
              id="delete-result-btn"
              className="btn btn-sm"
              style={{ background: 'hsla(348,100%,60%,0.10)', color: 'var(--clr-danger)', border: '1px solid hsla(348,100%,60%,0.25)' }}
              onClick={handleDelete}
            >
              <RiDeleteBin7Line /> Delete
            </button>
          </div>
        </div>

        <ResultCard result={result} />
      </div>
    </main>
  );
}
