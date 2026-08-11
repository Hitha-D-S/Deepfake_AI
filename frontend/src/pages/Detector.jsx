import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import api from '../services/api';
import UploadZone from '../components/UploadZone';
import ResultCard from '../components/ResultCard';
import { RiScanLine, RiRefreshLine } from 'react-icons/ri';

const STEPS = [
  'Uploading image…',
  'Preprocessing image…',
  'Extracting frequency features…',
  'Running AI detection…',
  'Generating report…',
];

export default function Detector() {
  const navigate              = useNavigate();
  const [file, setFile]       = useState(null);
  const [phase, setPhase]     = useState('idle');
  const [result, setResult]   = useState(null);
  const [error, setError]     = useState('');
  const [stepIdx, setStepIdx] = useState(0);
  const [elapsed, setElapsed] = useState(0);

  useEffect(() => {
    if (phase !== 'analysing') return;
    setStepIdx(0);
    setElapsed(0);
    const stepInterval = setInterval(() => setStepIdx(i => Math.min(i + 1, STEPS.length - 1)), 900);
    const timer        = setInterval(() => setElapsed(s => s + 1), 1000);
    return () => { clearInterval(stepInterval); clearInterval(timer); };
  }, [phase]);

  const handleAnalyse = async () => {
    if (!file) return;
    setError('');
    setResult(null);
    setPhase('analysing');

    const formData = new FormData();
    formData.append('file', file);

    try {
      const resp = await api.post('/api/detect', formData, {
        timeout: 60000,
      });
      setResult(resp.data);
      setPhase('done');
    } catch (err) {
      setError(err.message || 'Detection failed. Please try again.');
      setPhase('error');
    }
  };

  const handleReset = () => {
    setFile(null);
    setPhase('idle');
    setResult(null);
    setError('');
    setStepIdx(0);
  };

  return (
    <main className="page-main">
      <div className="container-sm">
        {/* Header */}
        <div className="page-header text-center">
          <span className="badge badge-primary mb-2">AI Image Analysis</span>
          <h1 className="page-title">Deepfake Image Detector</h1>
          <p className="page-sub">
            Upload a JPG or PNG image to instantly verify its authenticity
          </p>
        </div>

        {/* ── IDLE / ERROR: Upload ── */}
        {(phase === 'idle' || phase === 'error') && (
          <div className="animate-fadeInUp">
            <UploadZone onFileSelect={setFile} disabled={false} />

            {error && <div className="alert alert-danger mt-3 animate-fadeIn">{error}</div>}

            <button
              id="analyse-btn"
              className="btn btn-primary btn-xl"
              style={{ width: '100%', marginTop: '1.5rem' }}
              onClick={handleAnalyse}
              disabled={!file}
            >
              <RiScanLine /> Analyse Image
            </button>

            {/* Supported formats info */}
            <div className="card mt-4" style={{ padding: '1.5rem', textAlign: 'center' }}>
              <div style={{ fontSize: '2.5rem', marginBottom: '0.75rem' }}>🖼️</div>
              <h3 style={{ fontSize: '1rem', marginBottom: '0.35rem' }}>Supported Formats</h3>
              <div style={{ display: 'flex', justifyContent: 'center', gap: '0.75rem', marginTop: '0.5rem' }}>
                <span className="badge badge-primary" style={{ fontSize: '0.9rem', padding: '0.4rem 1rem' }}>JPG</span>
                <span className="badge badge-primary" style={{ fontSize: '0.9rem', padding: '0.4rem 1rem' }}>JPEG</span>
                <span className="badge badge-primary" style={{ fontSize: '0.9rem', padding: '0.4rem 1rem' }}>PNG</span>
              </div>
              <p style={{ color: 'var(--txt-muted)', fontSize: '0.84rem', marginTop: '0.75rem' }}>
                Max file size: 50 MB
              </p>
            </div>
          </div>
        )}

        {/* ── ANALYSING: Progress ── */}
        {phase === 'analysing' && (
          <div className="card card-glass text-center animate-scaleIn" style={{ padding: '3rem 2rem' }}>
            <div className="analysis-pulse">🔬</div>
            <h2 style={{ marginBottom: '0.5rem' }}>Analysing Image…</h2>
            <p style={{ color: 'var(--txt-muted)', marginBottom: '2rem', fontSize: '0.9rem' }}>
              {elapsed}s elapsed — running {STEPS.length} detection modules
            </p>
            <ul className="analysis-steps" style={{ maxWidth: '300px', margin: '0 auto' }}>
              {STEPS.map((s, i) => (
                <li key={i} className={i < stepIdx ? 'done' : i === stepIdx ? 'active' : ''}>
                  <span className="step-dot" />
                  {i < stepIdx ? '✓ ' : ''}{s}
                </li>
              ))}
            </ul>
          </div>
        )}

        {/* ── DONE: Results ── */}
        {phase === 'done' && result && (
          <div className="animate-fadeInUp">
            <ResultCard result={result} />
            <div style={{ display: 'flex', gap: '1rem', marginTop: '1.5rem', flexWrap: 'wrap' }}>
              <button
                id="scan-again-btn"
                className="btn btn-primary"
                style={{ flex: 1 }}
                onClick={handleReset}
              >
                <RiRefreshLine /> Scan Another Image
              </button>
              <button
                className="btn btn-ghost"
                style={{ flex: 1 }}
                onClick={() => navigate('/history')}
              >
                View History
              </button>
            </div>
          </div>
        )}
      </div>
    </main>
  );
}
