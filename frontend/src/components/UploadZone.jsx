import React, { useRef, useState } from 'react';
import { RiUploadCloud2Line, RiImageLine, RiCloseLine, RiFileCheckLine } from 'react-icons/ri';

const ACCEPT = '.jpg,.jpeg,.png';

function formatBytes(bytes) {
  if (bytes < 1024)    return `${bytes} B`;
  if (bytes < 1048576) return `${(bytes / 1024).toFixed(1)} KB`;
  return `${(bytes / 1048576).toFixed(1)} MB`;
}

export default function UploadZone({ onFileSelect, disabled = false }) {
  const inputRef        = useRef(null);
  const [drag, setDrag] = useState(false);
  const [file, setFile] = useState(null);
  const [preview, setPreview] = useState(null);
  const [error, setError]     = useState('');

  const handleFile = (f) => {
    if (!f) return;
    const ext = f.name.split('.').pop().toLowerCase();
    if (!['jpg', 'jpeg', 'png'].includes(ext)) {
      setError('Only JPG and PNG images are supported.');
      return;
    }
    setError('');
    setFile(f);
    onFileSelect(f);

    // Image preview
    const reader = new FileReader();
    reader.onload = e => setPreview(e.target.result);
    reader.readAsDataURL(f);
  };

  const handleDrop = (e) => {
    e.preventDefault();
    setDrag(false);
    const f = e.dataTransfer.files[0];
    if (f) handleFile(f);
  };

  const clearFile = (e) => {
    e.stopPropagation();
    setFile(null);
    setPreview(null);
    setError('');
    onFileSelect(null);
    if (inputRef.current) inputRef.current.value = '';
  };

  return (
    <div
      id="upload-zone"
      className={`upload-zone${drag ? ' drag-over' : ''}`}
      onClick={() => !disabled && inputRef.current?.click()}
      onDragOver={e => { e.preventDefault(); setDrag(true); }}
      onDragLeave={() => setDrag(false)}
      onDrop={handleDrop}
      style={{ cursor: disabled ? 'not-allowed' : 'pointer', opacity: disabled ? 0.6 : 1 }}
    >
      <input
        ref={inputRef}
        type="file"
        accept={ACCEPT}
        onChange={e => handleFile(e.target.files[0])}
        disabled={disabled}
      />

      {error && (
        <div className="alert alert-danger" style={{ marginBottom: '1rem' }}>{error}</div>
      )}

      {file ? (
        <div className="animate-scaleIn">
          {preview && (
            <img
              src={preview}
              alt="preview"
              style={{
                maxHeight: '180px', maxWidth: '100%',
                borderRadius: '12px', margin: '0 auto 1rem',
                objectFit: 'contain', border: '1px solid var(--border)'
              }}
            />
          )}
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', gap: '0.5rem', marginBottom: '0.5rem' }}>
            <RiFileCheckLine color="var(--clr-success)" size={20} />
            <span className="upload-title" style={{ color: 'var(--clr-success)' }}>Image Ready</span>
          </div>
          <p style={{ color: 'var(--txt-primary)', fontWeight: 600, marginBottom: '0.25rem', wordBreak: 'break-all' }}>
            {file.name}
          </p>
          <p className="upload-sub">{formatBytes(file.size)}</p>
          {!disabled && (
            <button
              id="clear-file-btn"
              className="btn btn-ghost btn-sm"
              onClick={clearFile}
              style={{ marginTop: '1rem' }}
            >
              <RiCloseLine /> Remove
            </button>
          )}
        </div>
      ) : (
        <>
          <div className="upload-icon">
            <RiImageLine style={{ color: 'var(--clr-primary)' }} />
          </div>
          <p className="upload-title">Drop your image here or click to browse</p>
          <p className="upload-sub">Supports JPG and PNG images up to 50 MB</p>
          <div className="upload-types" style={{ marginTop: '1.25rem' }}>
            <span className="badge badge-primary">JPG</span>
            <span className="badge badge-primary">JPEG</span>
            <span className="badge badge-primary">PNG</span>
          </div>
        </>
      )}
    </div>
  );
}
