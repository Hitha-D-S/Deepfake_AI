import React from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import {
  RiShieldCheckLine, RiScanLine, RiArrowRightLine,
  RiBrainLine, RiSpeedLine, RiLockLine, RiSearchLine,
  RiFileChartLine, RiUser3Line
} from 'react-icons/ri';

const FEATURES = [
  {
    icon: <RiSearchLine />, title: 'DCT Frequency Analysis',
    desc: 'Analyses the discrete cosine transform to detect unnatural frequency patterns left by AI generators.',
    color: 'hsla(193,100%,50%,0.12)', iconColor: 'var(--clr-primary)',
  },
  {
    icon: <RiBrainLine />, title: 'Noise Residual Detection',
    desc: 'Measures noise residuals — AI images are unnaturally over-smoothed, lacking real camera sensor grain.',
    color: 'hsla(271,91%,65%,0.12)', iconColor: 'var(--clr-accent)',
  },
  {
    icon: '🎨', title: 'AI Illustration Detection',
    desc: 'Detects white/solid backgrounds and clean palettes — hallmarks of AI-rendered art and illustration.',
    color: 'hsla(142,71%,50%,0.12)', iconColor: 'var(--clr-success)',
    isEmoji: true,
  },
  {
    icon: <RiSpeedLine />, title: 'Gradient Smoothness Check',
    desc: 'Real photos have rich gradient variation. AI images produce unnaturally smooth, perfect gradients.',
    color: 'hsla(38,100%,55%,0.12)', iconColor: 'var(--clr-warning)',
  },
  {
    icon: <RiFileChartLine />, title: 'Texture Analysis',
    desc: 'Measures blank patch ratio and local variance — AI images lack the natural texture diversity of real photos.',
    color: 'hsla(348,100%,60%,0.12)', iconColor: 'var(--clr-danger)',
  },
  {
    icon: <RiLockLine />, title: 'Secure & Private',
    desc: 'Uploaded images are processed locally and deleted immediately after analysis. Nothing is stored permanently.',
    color: 'hsla(193,100%,50%,0.08)', iconColor: 'var(--clr-primary-lt)',
  },
];

const STEPS = [
  { num: 1, title: 'Upload Image',  desc: 'Drag & drop or browse to select a JPG or PNG file (up to 50 MB).' },
  { num: 2, title: 'AI Analysis',   desc: 'Our 7-module engine runs frequency, noise, texture, and colour analysis.' },
  { num: 3, title: 'Get Result',    desc: 'View the Real/Fake verdict, confidence score, and full analysis breakdown.' },
];

const STATS = [
  { value: '7',    label: 'Detection Modules', icon: '🔬' },
  { value: 'JPG & PNG', label: 'Supported Formats', icon: '🖼️' },
  { value: '<3s',  label: 'Analysis Speed', icon: '⚡' },
  { value: 'Free', label: 'Always Free',    icon: '🛡️' },
];

export default function Home() {
  const { user } = useAuth();

  return (
    <>
      <title>DeepShield AI – Deepfake Image Detector</title>

      {/* ── Hero ── */}
      <section className="hero cyber-grid">
        <div className="orb orb-1" />
        <div className="orb orb-2" />
        <div className="orb orb-3" />
        <div className="scan-line" />
        <div className="container">
          <div className="hero-content" style={{ maxWidth: '680px' }}>
            <span className="badge badge-primary" style={{ marginBottom: '1.25rem', display: 'inline-flex' }}>
              🛡️ VTU AIML Mini Project
            </span>
            <h1 className="hero-title animate-fadeInUp">
              Detect <span className="gradient-text">Deepfake</span><br />Images Instantly
            </h1>
            <p className="hero-sub animate-fadeInUp delay-1">
              DeepShield AI uses 7 statistical analysis modules to verify whether a JPG or PNG
              image is authentic or AI-generated — with a detailed confidence score and PDF report.
            </p>
            <div className="hero-actions animate-fadeInUp delay-2">
              {user ? (
                <Link to="/detector" className="btn btn-primary btn-xl" id="hero-detect-btn">
                  <RiScanLine /> Scan an Image
                </Link>
              ) : (
                <>
                  <Link to="/register" className="btn btn-primary btn-xl" id="hero-register-btn">
                    <RiShieldCheckLine /> Get Started Free
                  </Link>
                  <Link to="/login" className="btn btn-outline btn-xl" id="hero-login-btn">
                    Sign In
                  </Link>
                </>
              )}
            </div>
          </div>
        </div>
      </section>

      {/* ── Stats ── */}
      <section style={{ background: 'var(--bg-surface)', padding: '2.5rem 0', borderBottom: '1px solid var(--border)' }}>
        <div className="container">
          <div className="grid-4">
            {STATS.map((s, i) => (
              <div key={i} className={`stat-card animate-fadeInUp delay-${i + 1}`}>
                <div className="stat-icon" style={{ background: 'var(--bg-surface-2)', fontSize: '1.6rem' }}>
                  {s.icon}
                </div>
                <div>
                  <div className="stat-value gradient-text">{s.value}</div>
                  <div className="stat-label">{s.label}</div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ── Features ── */}
      <section className="section">
        <div className="container">
          <div className="section-title">
            <span className="badge badge-primary mb-2">Detection Engine</span>
            <h2>7-Module Analysis Pipeline</h2>
            <p>Each uploaded image passes through seven independent analysis modules for maximum accuracy.</p>
          </div>
          <div className="grid-3">
            {FEATURES.map((f, i) => (
              <div key={i} className={`card animate-fadeInUp delay-${(i % 3) + 1}`}>
                <div className="card-body">
                  <div className="feature-icon" style={{ background: f.color, color: f.isEmoji ? undefined : f.iconColor, fontSize: f.isEmoji ? '1.8rem' : '1.7rem' }}>
                    {f.icon}
                  </div>
                  <h3 style={{ fontSize: '1.05rem', marginBottom: '0.5rem' }}>{f.title}</h3>
                  <p style={{ color: 'var(--txt-secondary)', fontSize: '0.88rem', lineHeight: 1.6 }}>{f.desc}</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ── How it Works ── */}
      <section className="section section-alt">
        <div className="container">
          <div className="section-title">
            <span className="badge badge-accent mb-2">Process</span>
            <h2>How It Works</h2>
            <p>Three simple steps to verify any image in seconds.</p>
          </div>
          <div className="steps-row">
            {STEPS.map((s, i) => (
              <div key={i} className={`step-item animate-fadeInUp delay-${i + 1}`}>
                <div className="step-num">{s.num}</div>
                <h4 style={{ marginBottom: '0.4rem', fontSize: '1rem' }}>{s.title}</h4>
                <p style={{ color: 'var(--txt-secondary)', fontSize: '0.88rem', lineHeight: 1.55 }}>{s.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ── CTA ── */}
      <section className="section">
        <div className="container">
          <div className="card-glass card-gradient text-center"
            style={{ padding: '4rem 2rem', borderRadius: '24px', position: 'relative', overflow: 'hidden' }}>
            <div className="orb" style={{
              width: '300px', height: '300px', top: '-80px', left: '50%',
              transform: 'translateX(-50%)',
              background: 'radial-gradient(var(--clr-primary), transparent 70%)',
              opacity: 0.2, position: 'absolute', animation: 'float 7s ease-in-out infinite'
            }} />
            <div style={{ position: 'relative', zIndex: 1 }}>
              <h2 style={{ color: '#fff', marginBottom: '0.75rem' }}>
                Is Your Image Real or AI?
              </h2>
              <p style={{ color: 'hsla(0,0%,100%,0.75)', marginBottom: '2rem', maxWidth: '480px', margin: '0 auto 2rem' }}>
                Upload any JPG or PNG and get an instant verdict — completely free, no sign-up required to learn more.
              </p>
              {user ? (
                <Link to="/detector" className="btn btn-primary btn-xl" id="cta-detect-btn">
                  <RiScanLine /> Scan an Image Now <RiArrowRightLine />
                </Link>
              ) : (
                <Link to="/register" className="btn btn-primary btn-xl" id="cta-signup-btn">
                  <RiShieldCheckLine /> Create Free Account <RiArrowRightLine />
                </Link>
              )}
            </div>
          </div>
        </div>
      </section>
    </>
  );
}
