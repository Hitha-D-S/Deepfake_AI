# DeepShield AI – Deepfake AI Tracker
> VTU AIML Mini Project | Full-Stack Web Application

## 🛡️ Overview
DeepShield AI is a deepfake detection platform that analyses images, videos, and audio files for signs of AI manipulation. It provides real-time authenticity scores with a detailed PDF report.

## 🚀 Quick Start

### Option 1 – One-click launcher
```
start.bat
```

### Option 2 – Manual

**Backend**
```bash
cd backend
python -m venv .venv
.venv\Scripts\activate       # Windows
pip install -r requirements.txt
python run.py
```

**Frontend**
```bash
cd frontend
npm install
npm run dev
```

Open: http://localhost:5173

## 📁 Project Structure
```
deepfake_ai/
├── backend/
│   ├── app/
│   │   ├── ai/              # Detection engine
│   │   │   ├── image_detector.py
│   │   │   ├── video_detector.py
│   │   │   ├── audio_detector.py
│   │   │   └── ensemble.py
│   │   ├── models/          # SQLAlchemy models
│   │   ├── routes/          # Flask blueprints
│   │   └── utils/           # Auth, PDF, file helpers
│   ├── requirements.txt
│   └── run.py
└── frontend/
    └── src/
        ├── components/      # Reusable UI components
        ├── context/         # Auth & Theme contexts
        ├── pages/           # Route-level pages
        └── services/        # Axios API client
```

## 🔬 Detection Methods
| Method | Applies To | Description |
|--------|-----------|-------------|
| DCT Frequency Analysis | Image | Detects GAN checkerboard artefacts |
| Noise Residual Analysis | Image | Measures Laplacian noise distribution |
| Block Compression Check | Image | 8×8 JPEG block discontinuity analysis |
| Texture Uniformity | Image | Local std-dev patch statistics |
| Frame Analysis | Video | Per-frame image detection |
| Temporal Consistency | Video | Cross-frame variance check |
| Spectral Centroid | Audio | Frequency distribution analysis |
| ZCR Pitch Analysis | Audio | Zero-crossing rate consistency |
| Energy / Silence | Audio | RMS silence pattern detection |

## 🛠️ Technologies
- **Frontend:** React 18, Vite, Vanilla CSS, react-icons
- **Backend:** Python 3.11, Flask, SQLite, JWT
- **AI:** NumPy, Pillow, OpenCV, librosa, scikit-learn
- **Reports:** ReportLab

## 📋 API Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /api/auth/register | Register new user |
| POST | /api/auth/login | Login |
| GET  | /api/auth/me | Current user |
| POST | /api/detect | Analyse media file |
| GET  | /api/history | Detection history |
| GET  | /api/history/\<id\> | Single record |
| DELETE | /api/history/\<id\> | Delete record |
| GET  | /api/report/\<id\> | Download PDF |
| GET  | /api/stats | User statistics |
