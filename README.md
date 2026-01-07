# AI Job Application Bot

Web application that automatically fills out job application forms using AI and web automation.

## Setup

### Backend
1. Install Python dependencies:
```bash
cd backend
pip install -r requirements.txt
```

2. Start Flask server:
```bash
python app.py
```

### Frontend
1. Install Node.js dependencies:
```bash
cd frontend
npm install
```

2. Start React app:
```bash
npm start
```

## Usage

1. Open http://localhost:3000 in your browser
2. Configure your personal information and OpenAI API key
3. Enter job application URL
4. Click "Start Application" to begin automated form filling

## Features

- Detects form fields automatically
- Uses AI to generate appropriate responses
- Handles text inputs, dropdowns, and file uploads
- Batch processing with delay between applications
- Results logging

## Safety

- Always review before submitting
- Test on practice forms first
- Respect website terms of service
- Use reasonable delays between applications