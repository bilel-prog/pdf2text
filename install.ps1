# PDF to Plain Content Explainer - Installation Script
# Run this in PowerShell to set up the environment

Write-Host "`n================================================================" -ForegroundColor Cyan
Write-Host "PDF to Plain Content Explainer - Installation" -ForegroundColor Cyan
Write-Host "================================================================`n" -ForegroundColor Cyan

# Check Python installation
Write-Host "Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "  ✓ $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "  ✗ Python not found!" -ForegroundColor Red
    Write-Host "`nPlease install Python 3.8+ from: https://www.python.org/downloads/" -ForegroundColor Yellow
    exit 1
}

# Check pip
Write-Host "`nChecking pip installation..." -ForegroundColor Yellow
try {
    $pipVersion = pip --version 2>&1
    Write-Host "  ✓ pip installed" -ForegroundColor Green
} catch {
    Write-Host "  ✗ pip not found!" -ForegroundColor Red
    exit 1
}

# Install dependencies
Write-Host "`nInstalling dependencies..." -ForegroundColor Yellow
Write-Host "  This may take a few minutes...`n" -ForegroundColor Gray

pip install -r requirements.txt

if ($LASTEXITCODE -eq 0) {
    Write-Host "`n  ✓ Dependencies installed successfully!" -ForegroundColor Green
} else {
    Write-Host "`n  ✗ Failed to install dependencies" -ForegroundColor Red
    exit 1
}

# Verify installation
Write-Host "`nVerifying installation..." -ForegroundColor Yellow
python setup_and_test.py

Write-Host "`n================================================================" -ForegroundColor Cyan
Write-Host "Installation Complete!" -ForegroundColor Cyan
Write-Host "================================================================" -ForegroundColor Cyan

Write-Host "`nQuick Start:" -ForegroundColor Yellow
Write-Host "  1. Place your PDF in this directory" -ForegroundColor White
Write-Host "  2. Run: python main.py your_document.pdf" -ForegroundColor White
Write-Host "  3. Find output in ./output/ folder`n" -ForegroundColor White

Write-Host "For help: python main.py -h`n" -ForegroundColor Gray
