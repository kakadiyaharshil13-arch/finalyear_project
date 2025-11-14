# ScamShield Full Stack Setup Guide

## Overview
ScamShield is a full-stack application for reporting and detecting phishing scams using Flask (Python) for the backend and React for the frontend.

## Prerequisites
- Python 3.8 or higher
- Node.js 14 or higher
- npm or yarn package manager

## Backend Setup (Flask)

### 1. Navigate to Backend Directory
```bash
cd Backend
```

### 2. Create Virtual Environment
```bash
python -m venv .venv
```

### 3. Activate Virtual Environment
**Windows:**
```bash
.venv\Scripts\activate
```

**macOS/Linux:**
```bash
source .venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Set Environment Variables
Copy `.env.example` to `.env` and update values:
```bash
cp .env.example .env
```

Edit `.env` file with your configuration:
- Set a secure `SECRET_KEY`
- Configure `DATABASE_URL` if using a different database

### 6. Initialize Database
```bash
python init_db.py
```

### 7. Run Backend Server
```bash
python run.py
```

The backend will start at `http://localhost:5000`

## Frontend Setup (React)

### 1. Navigate to Frontend Directory
```bash
cd ScamShield-main
```

### 2. Install Dependencies
```bash
npm install
```

### 3. Set Environment Variables
Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```

Update the `.env` file if your backend runs on a different port.

### 4. Start Development Server
```bash
npm start
```

The frontend will start at `http://localhost:3000`

## Running the Full Stack

1. **Start Backend First:**
   - Navigate to `Backend` directory
   - Activate virtual environment: `.venv\Scripts\activate` (Windows) or `source .venv/bin/activate` (macOS/Linux)
   - Run: `python run.py`

2. **Start Frontend:**
   - In a new terminal, navigate to `ScamShield-main` directory
   - Run: `npm start`

3. **Access the Application:**
   - Open browser and go to `http://localhost:3000`

## API Endpoints

### Scam Reports
- `GET /api/reports` - Get all scam reports
- `POST /api/report` - Submit a new scam report
- `GET /api/search?q={query}&type={type}&risk={risk}` - Search scam reports

### Dashboard
- `GET /api/dashboard` - Get dashboard statistics

### ML Analysis
- `POST /api/analyze` - Analyze content for phishing indicators using BERT + heuristics
- `GET /api/analyze/methods` - Get available analysis methods and BERT model status

### Authentication
- `POST /api/login` - User authentication (placeholder)

## Project Structure

```
Backend/
├── app/
│   ├── __init__.py
│   ├── models/
│   │   └── scam.py
│   └── routes/
│       ├── __init__.py
│       ├── scam.py
│       ├── dashboard.py
│       ├── auth.py
│       └── ml_analysis.py
├── run.py
├── init_db.py
├── requirements.txt
└── .env.example

ScamShield-main/
├── src/
│   ├── App.js
│   ├── apiService.js
│   ├── home.jsx
│   ├── report.jsx
│   ├── search.jsx
│   ├── dashboard.jsx
│   └── auth.jsx
├── public/
├── package.json
└── .env.example
```

## Features

- **Report Scams:** Submit reports for various types of scams (UPI fraud, phishing emails, websites)
- **Search & Lookup:** Search for reported scams by various criteria
- **AI Analysis:** Advanced phishing detection using fine-tuned BERT model + heuristic analysis
- **Dashboard:** View statistics and analytics on scam reports
- **Real-time Data:** Backend API provides real-time data to the frontend
- **Multiple Detection Methods:** Choose between BERT AI, rule-based, or hybrid analysis

## Development Notes

- The backend uses SQLite by default for simplicity
- CORS is configured to allow requests from the React frontend
- **BERT Integration:** Uses the fine-tuned `ealvaradob/bert-finetuned-phishing` model from Hugging Face
- **Hybrid Detection:** Combines BERT AI with rule-based heuristics for improved accuracy
- **GPU Support:** Automatically uses GPU if available for faster BERT inference
- Error handling is implemented for offline/server unavailable scenarios
- Fallback to heuristic analysis if BERT model fails to load

## Troubleshooting

### Backend Issues
- Ensure Python virtual environment is activated
- Check if port 5000 is available
- Verify database initialization completed successfully

### Frontend Issues
- Ensure Node.js and npm are installed correctly
- Check if port 3000 is available
- Verify API_BASE_URL in environment variables points to the correct backend URL

### CORS Issues
- Ensure backend CORS configuration includes the frontend URL
- Check browser console for CORS-related errors

## Next Steps

1. **Enhance ML Model:** Replace basic heuristics with trained BERT model
2. **Add Authentication:** Implement proper user authentication system
3. **Database Migration:** Move from SQLite to PostgreSQL for production
4. **Add Tests:** Implement unit and integration tests
5. **Deploy:** Set up production deployment configuration