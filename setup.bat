@echo off
echo Setting up Renovation Ecotech project...

echo Installing root dependencies...
npm install

echo Installing frontend dependencies...
cd frontend
call npm install
cd ..

echo Setting up backend...
cd backend
python -m venv venv
call venv\Scripts\activate
pip install -r requirements.txt
cd ..

echo.
echo ========================================
echo Setup complete!
echo.
echo To start both frontend and backend:
echo   npm run dev
echo.
echo Or start separately:
echo   Frontend: npm run dev:frontend
echo   Backend: npm run dev:backend
echo ========================================
echo.
pause