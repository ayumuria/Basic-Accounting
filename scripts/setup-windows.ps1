param(
  [switch]$IncludeDatabase,
  [switch]$IncludeManimDemo
)
$ErrorActionPreference = "Stop"

function Install-WingetPackage([string]$Id, [string]$Label) {
  Write-Host "`n== $Label ==" -ForegroundColor Cyan
  $found = winget list --id $Id -e --accept-source-agreements 2>$null
  if ($LASTEXITCODE -eq 0 -and $found -match [regex]::Escape($Id)) {
    Write-Host "$Label already installed."
    return
  }
  winget install --id $Id -e --accept-package-agreements --accept-source-agreements
  if ($LASTEXITCODE -ne 0) { throw "Installation failed: $Label ($Id)" }
}

if (-not (Get-Command winget -ErrorAction SilentlyContinue)) {
  throw "winget is unavailable. Update App Installer from Microsoft Store, then rerun this script."
}

Install-WingetPackage "Git.Git" "Git for Windows"
Install-WingetPackage "OpenJS.NodeJS.24" "Node.js 24 (includes npm)"
Install-WingetPackage "Rustlang.Rustup" "Rustup"
Install-WingetPackage "Python.Python.3.12" "Python 3.12"
Install-WingetPackage "Gyan.FFmpeg" "FFmpeg and ffprobe"
Install-WingetPackage "astral-sh.uv" "uv Python tool runner"
Install-WingetPackage "eSpeak-NG.eSpeak-NG" "eSpeak NG (optional local narration renderer)"

if ($IncludeDatabase) {
  Install-WingetPackage "PostgreSQL.PostgreSQL.17" "PostgreSQL 17"
  Write-Host "PostgreSQL installed. Create a dedicated local database and set VOICE_DATABASE_URL as described in docs/DEVELOPER-SETUP-WINDOWS.md." -ForegroundColor Yellow
}

# Refresh PATH for this process after package installation.
$env:Path = [Environment]::GetEnvironmentVariable("Path", "Machine") + ";" + [Environment]::GetEnvironmentVariable("Path", "User")

if (Get-Command rustup -ErrorAction SilentlyContinue) {
  rustup toolchain install 1.100.1 --profile minimal --component rustfmt
  if ($LASTEXITCODE -ne 0) { throw "Rust 1.100.1 installation failed." }
}

if (-not (Test-Path "Cargo.toml") -or -not (Test-Path "package-lock.json")) {
  throw "Run this script from the repository root (the folder containing Cargo.toml and package-lock.json)."
}

Write-Host "`n== Install frontend dependencies ==" -ForegroundColor Cyan
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "npm ci failed." }

Write-Host "`n== Install Python renderer dependency ==" -ForegroundColor Cyan
py -3.12 -m venv .venv
if ($LASTEXITCODE -ne 0) { throw "Could not create the Python 3.12 virtual environment." }
& .\.venv\Scripts\python.exe -m pip install --upgrade pip Pillow
if ($LASTEXITCODE -ne 0) { throw "Python dependency installation failed." }

Write-Host "`n== Verify tools ==" -ForegroundColor Cyan
node --version
npm --version
rustc +1.100.1 --version
cargo +1.100.1 --version
py -3.12 --version
ffmpeg -version | Select-Object -First 1
ffprobe -version | Select-Object -First 1
uv --version
if (Get-Command espeak-ng -ErrorAction SilentlyContinue) { espeak-ng --version } else { Write-Warning "eSpeak NG command is not on PATH yet; reopen PowerShell and verify it before using the offline narration renderer." }

Write-Host "`n== Build CSS and check JavaScript ==" -ForegroundColor Cyan
npm run css:build
if ($LASTEXITCODE -ne 0) { throw "Tailwind CSS build failed." }
node --check web/voice.js
if ($LASTEXITCODE -ne 0) { throw "Voice Studio JavaScript syntax check failed." }
node --check web/voice-library.js
if ($LASTEXITCODE -ne 0) { throw "Voice library JavaScript syntax check failed." }

Write-Host "`n== Rust format and test ==" -ForegroundColor Cyan
cargo +1.100.1 fmt --check
if ($LASTEXITCODE -ne 0) { throw "Rust formatting check failed." }
cargo +1.100.1 test --locked
if ($LASTEXITCODE -ne 0) { throw "Rust tests failed. On a fresh Windows PC, install Visual Studio Build Tools with the Desktop development with C++ workload and retry." }

if ($IncludeManimDemo) {
  Write-Host "`n== Check optional Manim demo ==" -ForegroundColor Cyan
  uvx --python 3.12 manim@0.22.1 --version
  if ($LASTEXITCODE -ne 0) { throw "Manim demo setup failed." }
}

Write-Host "`nSetup checks completed. Voice recording uses your browser microphone; it does not require a voice-cloning service." -ForegroundColor Green
