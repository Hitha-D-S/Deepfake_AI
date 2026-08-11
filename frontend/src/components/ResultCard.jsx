import React from 'react';
import ConfidenceRing from './ConfidenceRing';
import { RiImageLine, RiAlertLine, RiCheckboxCircleLine, RiFilePdfLine } from 'react-icons/ri';
import api from '../services/api';

function MediaIcon({ size = 22 }) {
  return <RiImageLine size={size} className="media-type-image" />;
}

function AnalysisRow({ label, value, isFail }) {
  return (
    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center',
      padding: '0.55rem 0', borderBottom: '1px solid var(--border)', fontSize: '0.9rem' }}>
      <span style={{ color: 'var(--txt-secondary)' }}>{label}</span>
      <span style={{ fontWeight: 700, color: isFail ? 'var(--clr-danger)' : 'var(--txt-primary)' }}>
        {value}
      </span>
    </div>
  );
}

export default function ResultCard({ result, onDownload }) {
  if (!result) return null;

  const isFake     = result.verdict === 'FAKE';
  const isDocument = result.verdict === 'DOCUMENT';
  const analysis   = result.analysis || {};
  const summary    = result.summary  || {};

  const handleDownload = () => {
    if (!result.id) return;
    const token = localStorage.getItem('ds_token');
    const url   = `/api/report/${result.id}`;
    fetch(url, { headers: { Authorization: `Bearer ${token}` } })
      .then(r => r.blob())
      .then(blob => {
        const blobUrl = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = blobUrl;
        a.download = `deepshield_report_${result.id}.pdf`;
        a.click();
        URL.revokeObjectURL(blobUrl);
      });
  };

  return (
    <div className="animate-scaleIn">
      {/* Verdict Banner */}
      <div className={`verdict-banner ${isDocument ? 'verdict-document' : isFake ? 'verdict-fake' : 'verdict-real'} mb-4`}>
        <div style={{ fontSize: '3rem', marginBottom: '0.5rem' }}>
          {isDocument ? '📄' : isFake ? '⚠️' : '✅'}
        </div>
        <div className="verdict-label">{result.verdict}</div>
        <p style={{ color: 'var(--txt-secondary)', fontSize: '1rem', margin: '0.5rem 0 1.5rem' }}>
          {isDocument
            ? 'This image appears to be a document screenshot. Deepfake analysis is not applicable.'
            : isFake
              ? 'This media shows signs of AI manipulation or deepfake generation.'
              : 'This media appears authentic with no significant manipulation detected.'
          }
        </p>

        {/* Rings Row */}
        <div style={{ display: 'flex', justifyContent: 'center', gap: '3rem', flexWrap: 'wrap' }}>
          <ConfidenceRing
            value={result.confidence}
            size={120}
            color="auto"
            label="Confidence"
          />
          {!isDocument && (
            <ConfidenceRing
              value={result.fake_probability}
              size={120}
              color={isFake ? 'var(--clr-danger)' : 'var(--clr-success)'}
              label="Fake Probability"
            />
          )}
        </div>
      </div>

      {/* Meta info */}
      <div className="card mb-3">
        <div className="card-header">
          <MediaIcon type={result.media_type} /> File Information
        </div>
        <div className="card-body" style={{ paddingTop: '1rem' }}>
          <AnalysisRow label="Filename"   value={result.original_name} />
          <AnalysisRow label="Media Type" value={(result.media_type || '').toUpperCase()} />

          <AnalysisRow label="Detection Method" value={summary.method || 'Statistical Analysis'} />
          <AnalysisRow
            label="Checks Passed"
            value={`${(summary.total_checks || 0) - (summary.failed_checks || 0)} / ${summary.total_checks || 0}`}
          />
        </div>
      </div>

      {/* Analysis Breakdown */}
      {Object.keys(analysis).length > 0 && (
        <div className="card mb-3">
          <div className="card-header">🔬 Analysis Breakdown</div>
          <div className="card-body" style={{ paddingTop: '1rem' }}>
            {Object.entries(analysis).map(([section, data]) => {
              if (!data || typeof data !== 'object') return null;
              return (
                <div key={section} style={{ marginBottom: '1.25rem' }}>
                  <p style={{
                    fontWeight: 700, fontSize: '0.82rem', textTransform: 'uppercase',
                    color: 'var(--txt-muted)', letterSpacing: '0.06em', marginBottom: '0.5rem'
                  }}>
                    {section.replace(/_/g, ' ')}
                  </p>
                  {Object.entries(data).map(([key, val]) => {
                    if (key === 'fake_indicators' || key === 'max_indicators') return null;
                    if (Array.isArray(val)) return null;
                    const isFail = key === 'fake_indicators' && val > 0;
                    return (
                      <AnalysisRow
                        key={key}
                        label={key.replace(/_/g, ' ').replace(/\b\w/g, c => c.toUpperCase())}
                        value={typeof val === 'number' ? val.toFixed?.(4) ?? val : String(val)}
                        isFail={isFail}
                      />
                    );
                  })}
                </div>
              );
            })}
          </div>
        </div>
      )}

      {/* Download Report */}
      {result.id && (
        <button
          id="download-pdf-btn"
          className="btn btn-outline"
          onClick={handleDownload}
          style={{ width: '100%' }}
        >
          <RiFilePdfLine /> Download PDF Report
        </button>
      )}
    </div>
  );
}
