$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $Root

Write-Host ""
Write-Host "MIDCRUSH AI Desktop - Windows setup" -ForegroundColor Cyan
Write-Host "This installer creates a local Python environment in desktop\.venv."
Write-Host ""

$PythonVersion = $null
foreach ($Version in @("3.12", "3.11", "3.13")) {
    try {
        & py "-$Version" -c "import sys; raise SystemExit(0 if sys.version_info >= (3,11) and sys.version_info < (3,14) else 1)" 2>$null
        if ($LASTEXITCODE -eq 0) {
            $PythonVersion = $Version
            break
        }
    } catch {
        # Try the next supported Python version.
    }
}

if (-not $PythonVersion) {
    Write-Host "Python 3.11, 3.12, or 3.13 (64-bit) was not found." -ForegroundColor Red
    Write-Host "Install Python 3.12 from https://www.python.org/downloads/windows/ and enable the Python launcher."
    exit 1
}

Write-Host "Using Python $PythonVersion"
$VenvPython = Join-Path $Root ".venv\Scripts\python.exe"

if (-not (Test-Path $VenvPython)) {
    & py "-$PythonVersion" -m venv (Join-Path $Root ".venv")
    if ($LASTEXITCODE -ne 0) { throw "Could not create the virtual environment." }
}

& $VenvPython -m pip install --upgrade pip
if ($LASTEXITCODE -ne 0) { throw "Could not update pip." }

Write-Host ""
Write-Host "Installing MIDCRUSH AI dependencies and browser support..." -ForegroundColor Cyan
& $VenvPython (Join-Path $Root "setup.py")
if ($LASTEXITCODE -ne 0) { throw "Dependency setup failed. Read the error above and retry this script." }

Write-Host ""
Write-Host "Setup completed." -ForegroundColor Green
Write-Host "Start MIDCRUSH AI with: .\run_windows.bat"
