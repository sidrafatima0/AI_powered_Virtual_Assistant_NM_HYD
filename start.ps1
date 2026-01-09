# NMIMS Chatbot - Windows PowerShell Startup Script
# This script sets up and starts both Admin and User services

Write-Host "=" -NoNewline -ForegroundColor Cyan
Write-Host ("=" * 59) -ForegroundColor Cyan
Write-Host "NMIMS Campus Assistant - Startup Script" -ForegroundColor Yellow
Write-Host "=" -NoNewline -ForegroundColor Cyan
Write-Host ("=" * 59) -ForegroundColor Cyan
Write-Host ""

# Check if .env exists
if (-not (Test-Path ".env")) {
    Write-Host "ERROR: .env file not found!" -ForegroundColor Red
    Write-Host "Please create .env file from .env.example" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Quick setup:" -ForegroundColor Cyan
    Write-Host "  1. Copy-Item .env.example .env" -ForegroundColor White
    Write-Host "  2. Edit .env with your AWS credentials" -ForegroundColor White
    Write-Host "  3. Run: python generate_credentials.py" -ForegroundColor White
    Write-Host ""
    exit 1
}

Write-Host "✓ Found .env file" -ForegroundColor Green
Write-Host ""

# Ask user which method they want to use
Write-Host "Choose startup method:" -ForegroundColor Yellow
Write-Host "  1. Docker (Recommended)" -ForegroundColor White
Write-Host "  2. Manual Python (Development)" -ForegroundColor White
Write-Host ""
$choice = Read-Host "Enter choice (1 or 2)"

if ($choice -eq "1") {
    Write-Host ""
    Write-Host "Starting with Docker..." -ForegroundColor Cyan
    Write-Host ""
    
    # Check if Docker is running
    try {
        docker ps | Out-Null
        Write-Host "✓ Docker is running" -ForegroundColor Green
    }
    catch {
        Write-Host "ERROR: Docker is not running!" -ForegroundColor Red
        Write-Host "Please start Docker Desktop first" -ForegroundColor Yellow
        exit 1
    }
    
    # Build and start containers
    Write-Host ""
    Write-Host "Building and starting containers..." -ForegroundColor Cyan
    docker-compose up --build
    
} elseif ($choice -eq "2") {
    Write-Host ""
    Write-Host "Starting manually with Python..." -ForegroundColor Cyan
    Write-Host ""
    
    # Check Python
    try {
        $pythonVersion = python --version
        Write-Host "✓ Found Python: $pythonVersion" -ForegroundColor Green
    }
    catch {
        Write-Host "ERROR: Python not found!" -ForegroundColor Red
        Write-Host "Please install Python 3.10 or later" -ForegroundColor Yellow
        exit 1
    }
    
    Write-Host ""
    Write-Host "This will open 2 terminal windows:" -ForegroundColor Yellow
    Write-Host "  - Window 1: Admin Service (Port 5000)" -ForegroundColor White
    Write-Host "  - Window 2: User Service (Port 8086)" -ForegroundColor White
    Write-Host ""
    Write-Host "Press any key to continue..." -ForegroundColor Cyan
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
    
    # Start Admin Service in new window
    Start-Process powershell -ArgumentList @"
-NoExit -Command `"
Write-Host 'ADMIN SERVICE' -ForegroundColor Yellow;
Write-Host '=============' -ForegroundColor Yellow;
Write-Host '';
cd '$PSScriptRoot\Admin';
if (-not (Test-Path 'venv')) {
    Write-Host 'Creating virtual environment...' -ForegroundColor Cyan;
    python -m venv venv;
}
.\venv\Scripts\Activate.ps1;
Write-Host 'Installing dependencies...' -ForegroundColor Cyan;
pip install -r requirements.txt -q;
Write-Host '';
Write-Host '✓ Admin service starting on http://localhost:5000' -ForegroundColor Green;
Write-Host '';
python app.py
`"
"@
    
    Start-Sleep -Seconds 2
    
    # Start User Service in new window
    Start-Process powershell -ArgumentList @"
-NoExit -Command `"
Write-Host 'USER SERVICE' -ForegroundColor Yellow;
Write-Host '============' -ForegroundColor Yellow;
Write-Host '';
cd '$PSScriptRoot\User';
if (-not (Test-Path 'venv')) {
    Write-Host 'Creating virtual environment...' -ForegroundColor Cyan;
    python -m venv venv;
}
.\venv\Scripts\Activate.ps1;
Write-Host 'Installing dependencies...' -ForegroundColor Cyan;
pip install -r requirements.txt -q;
Write-Host '';
Write-Host '✓ User service starting on http://localhost:8086' -ForegroundColor Green;
Write-Host '';
python app.py
`"
"@
    
    Write-Host ""
    Write-Host "✓ Services starting in separate windows..." -ForegroundColor Green
    Write-Host ""
    Write-Host "Access points:" -ForegroundColor Yellow
    Write-Host "  Admin Panel: http://localhost:5000" -ForegroundColor White
    Write-Host "  Chatbot:     http://localhost:8086" -ForegroundColor White
    Write-Host ""
    Write-Host "Press Ctrl+C in each window to stop the services" -ForegroundColor Cyan
    
} else {
    Write-Host "Invalid choice. Exiting." -ForegroundColor Red
    exit 1
}
