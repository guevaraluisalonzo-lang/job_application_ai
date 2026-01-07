@echo off
echo Starting AI Job Application Bot...

echo Installing backend dependencies...
cd backend
pip install -r requirements.txt

echo Installing frontend dependencies...
cd ..\frontend
npm install

echo Starting backend server...
cd ..\backend
start python app.py

echo Starting frontend...
cd ..\frontend
npm start

echo Both servers are starting. Frontend will open at http://localhost:3000