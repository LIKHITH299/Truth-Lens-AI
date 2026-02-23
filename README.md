# Fake News Detection System

A production-ready full-stack application for verifying news content using Machine Learning.

## Features
- **Real ML Engine**: Multiple classifiers (Logistic Regression, Random Forest, etc.) with automatic best-model selection.
- **FastAPI Backend**: Clean architecture with CORS and ready for deployment.
- **Modern Frontend**: React + Vite + Tailwind CSS with glassmorphism design and smooth animations.
- **Persistence**: Local storage based history for tracking past verifications.

## Getting Started

### Prerequisites
- Python 3.8+
- Node.js 16+

### 1. Backend Setup
```bash
cd backend
pip install -r requirements.txt
# Run training once to generate models (data already included in backend/model/data)
python model/train.py
# Start the API server
python main.py
```
The API will be available at `http://localhost:8000`.

### 2. Frontend Setup
```bash
cd frontend
npm install
npm run dev
```
The app will be available at `http://localhost:5173`.

### 3. Usage
- Go to the **Detection** page.
- Paste news text into the textarea.
- Click **Predict News** to see the classification and confidence score.
- View previous results in the **History** page.

## Deployment

### Backend (Render)
- Connect your repo to Render.
- Build Command: `pip install -r backend/requirements.txt && python backend/model/train.py`
- Start Command: `uvicorn backend.main:app --host 0.0.0.0 --port $PORT`

### Frontend (Vercel)
- Connect your repo to Vercel.
- Framework Preset: `Vite`.
- Environment Variable: `VITE_API_URL` set to your backend URL.
