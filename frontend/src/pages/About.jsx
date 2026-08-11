import React from 'react';
import { Link } from 'react-router-dom';

const TEAM = [
  { name: 'Hitha D S', role: 'Developer' },
  { name: 'Rakshitha H R', role: 'Developer' },
];

const TECH = [
  { cat: 'Frontend',  items: ['React 18', 'Vite', 'Vanilla CSS', 'react-icons'] },
  { cat: 'Backend',   items: ['Python 3.11', 'Flask', 'Flask-JWT-Extended', 'SQLite'] },
  { cat: 'AI / ML',   items: ['NumPy', 'Pillow', 'scikit-learn'] },
  { cat: 'Reports',   items: ['ReportLab (PDF)', 'bcrypt (Auth)'] },
];

const METHODS = [
  {
    icon: '📊', title: 'DCT Frequency Analysis',
    desc: 'Analyses the discrete cosine transform of image blocks to detect unnatural high/low frequency imbalances left by GAN generators.',
  },
  {
    icon: '🌊', title: 'Noise Residual Analysis',
    desc: 'Compares the image to a Gaussian-blurred version. Real cameras produce natural sensor noise; AI images are unnaturally smooth.',
  },
  {
    icon: '🏛️', title: 'Block Compression Analysis',
    desc: 'Measures 8×8 block boundary discontinuities. AI-generated PNGs with clean backgrounds show abnormally low block scores.',
  },
  {
    icon: '🧩', title: 'Texture Smoothness Analysis',
    desc: 'Measures the fraction of near-blank texture patches. AI art has many near-zero variance patches compared to real photographs.',
  },
  {
    icon: '🎨', title: 'Background Detection',
    desc: 'Detects near-white or solid-colour backgrounds. AI-illustrated images on white backgrounds are a strong deepfake signal.',
  },
  {
    icon: '📐', title: 'Gradient Smoothness',
    desc: 'Real photos have a rich distribution of local gradient magnitudes. AI renders produce unnaturally smooth, perfect gradients.',
  },
  {
    icon: '🎭', title: 'Colour Cluster Analysis',
    desc: 'Quantises pixel colours into 32-level bins. AI images use restricted synthetic palettes compared to real photo colour richness.',
  },
];

export default function About() {
  return (
    <main className="page-main">
      <div className="container" style={{ maxWidth: '900px' }}>
        {/* Hero */}
        <div className="text-center" style={{ padding: '3rem 0 2rem' }}>
          <span className="badge badge-primary mb-3">VTU AIML Mini Project – 2026</span>
          <h1 className="animate-fadeInUp">About <span className="gradient-text">DeepShield AI</span></h1>
          <p style={{ color: 'var(--txt-secondary)', fontSize: '1.05rem', maxWidth: '600px', margin: '1rem auto 0', lineHeight: 1.7 }}>
            DeepShield AI is a full-stack deepfake image detection platform. It verifies
            whether a JPG or PNG image is authentic or AI-generated using seven independent
            statistical analysis modules — no GPU or pre-trained model required.
          </p>
        </div>

        {/* Problem Statement */}
        <div className="card mb-4 animate-fadeInUp delay-1">
          <div className="card-header">💡 Problem Statement</div>
          <div className="card-body">
            <p style={{ color: 'var(--txt-secondary)', lineHeight: 1.75 }}>
              AI image generation technology (GANs, Stable Diffusion, Midjourney, DALL·E, etc.)
              can produce photorealistic fake images and convincing AI-illustrated art that are
              increasingly difficult to distinguish from real photographs. This poses serious threats
              through misinformation, identity fraud, fake evidence, and impersonation. DeepShield AI
              provides a free, accessible tool to verify image authenticity in real time.
            </p>
          </div>
        </div>

        {/* Detection Methods */}
        <div className="section-title mb-3">
          <h2>Detection Methodology</h2>
          <p>7 independent modules analyse every uploaded image for signs of AI generation.</p>
        </div>
        <div className="grid-2 mb-4">
          {METHODS.map((m, i) => (
            <div key={i} className={`card animate-fadeInUp delay-${i % 2 + 1}`}>
              <div className="card-body">
                <div style={{ fontSize: '2rem', marginBottom: '0.75rem' }}>{m.icon}</div>
                <h3 style={{ fontSize: '1rem', marginBottom: '0.5rem' }}>{m.title}</h3>
                <p style={{ color: 'var(--txt-secondary)', fontSize: '0.88rem', lineHeight: 1.6 }}>{m.desc}</p>
              </div>
            </div>
          ))}
        </div>

        {/* System Architecture */}
        <div className="card mb-4 animate-fadeInUp">
          <div className="card-header">🏗️ System Architecture</div>
          <div className="card-body">
            <div style={{ display: 'flex', flexDirection: 'column', gap: '0.4rem', fontFamily: 'var(--font-mono)', fontSize: '0.85rem' }}>
              {[
                ['User uploads JPG / PNG', 'var(--clr-primary)'],
                ['↓', 'var(--txt-muted)'],
                ['React Frontend (Vite)', 'var(--clr-accent)'],
                ['↓', 'var(--txt-muted)'],
                ['Flask API – File Validation', 'var(--clr-warning)'],
                ['↓', 'var(--txt-muted)'],
                ['Image Preprocessor (Pillow → 256×256 grayscale)', 'var(--clr-warning)'],
                ['↓', 'var(--txt-muted)'],
                ['7-Module Analysis Engine (NumPy)', 'var(--clr-success)'],
                ['↓', 'var(--txt-muted)'],
                ['Weighted Score → Real / Fake Verdict + Confidence', 'var(--clr-primary)'],
                ['↓', 'var(--txt-muted)'],
                ['SQLite DB → User History + PDF Report (ReportLab)', 'var(--clr-accent)'],
              ].map(([text, color], i) => (
                <div key={i} style={{ color, paddingLeft: text === '↓' ? '1.5rem' : '0' }}>{text}</div>
              ))}
            </div>
          </div>
        </div>

        {/* Technologies */}
        <div className="section-title mb-3"><h2>Technologies Used</h2></div>
        <div className="grid-2 mb-4">
          {TECH.map((t, i) => (
            <div key={i} className="card">
              <div className="card-header">{t.cat}</div>
              <div className="card-body" style={{ paddingTop: '1rem' }}>
                <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.5rem' }}>
                  {t.items.map(item => (
                    <span key={item} className="badge badge-muted">{item}</span>
                  ))}
                </div>
              </div>
            </div>
          ))}
        </div>

        {/* Team */}
        <div className="card mb-4">
          <div className="card-header">👥 Project Team</div>
          <div className="card-body" style={{ display: 'flex', flexWrap: 'wrap', gap: '1.25rem' }}>
            {TEAM.map((m, i) => (
              <div key={i} style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
                <div style={{
                  width: '46px', height: '46px', borderRadius: '50%',
                  background: 'linear-gradient(135deg, var(--clr-primary-dk), var(--clr-primary))',
                  display: 'flex', alignItems: 'center', justifyContent: 'center',
                  fontWeight: 800, color: 'var(--txt-inverse)', fontSize: '1.1rem',
                }}>
                  {m.name[0]}
                </div>
                <div>
                  <p style={{ fontWeight: 700 }}>{m.name}</p>
                  <p style={{ fontSize: '0.82rem', color: 'var(--txt-muted)' }}>{m.role}</p>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* CTA */}
        <div className="text-center" style={{ padding: '2rem 0' }}>
          <Link to="/detector" className="btn btn-primary btn-lg" id="about-detect-btn">
            🛡️ Try DeepShield AI
          </Link>
        </div>
      </div>
    </main>
  );
}
