# Windows setup · Basic Accounting Creator Studio

This setup installs the repository's core development tools and checks the Voice Studio files.

## 1. Download and open the repository

Clone or download [ayumuria/Basic-Accounting](https://github.com/ayumuria/Basic-Accounting). Open PowerShell in the repository root, where `Cargo.toml` and `package-lock.json` are located.

## 2. Run the setup script

Allow scripts for this one PowerShell process, then run:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\scripts\setup-windows.ps1
```

The script installs Git for Windows, Node.js 24/npm, Rustup and the pinned Rust 1.100.1 toolchain, Python 3.12, FFmpeg/ffprobe, and uv. It then runs `npm ci`, creates a local Python virtual environment, installs Pillow, builds Tailwind CSS, checks Voice Studio JavaScript, and runs Rust formatting and tests.

To install PostgreSQL 17 as well:

```powershell
.\scripts\setup-windows.ps1 -IncludeDatabase
```

To also verify the optional Manim 0.22.1 video demo:

```powershell
.\scripts\setup-windows.ps1 -IncludeManimDemo
```

The first run needs internet access. Restart PowerShell after installation if a newly installed command is not on PATH.

## 3. Windows C++ build tools

If Rust reports that the linker or MSVC tools are missing, install Visual Studio Build Tools 2022 and select **Desktop development with C++**. Reopen PowerShell and rerun the checks.

## 4. Run Creator Studio

From the repository root:

```powershell
cargo +1.100.1 run --locked
```

Open `http://127.0.0.1:8080` and choose Voice Studio. Use Chrome or Edge and allow microphone access only when you press **Mulai rekam**.

## 5. Optional PostgreSQL storage for voice recordings

Voice recording and download work in the browser, but persistent library storage requires a dedicated local PostgreSQL database. Do not reuse another app's database.

After installing PostgreSQL, create a database named `basic_accounting_voice` using pgAdmin or psql. Set the connection string in the same PowerShell session before starting the app:

```powershell
$env:VOICE_DATABASE_URL = "postgresql://postgres:YOUR_LOCAL_PASSWORD@localhost:5432/basic_accounting_voice"
cargo +1.100.1 run --locked
```

Replace the placeholder with the password you chose during PostgreSQL setup. Keep this value private; never commit it to GitHub. The voice migrations run automatically at startup. If this variable is not set, the app can still run but the voice library cannot persist recordings.

## 6. Two recording profiles

- **Style 1 — Pure Indonesia Natural:** Indonesian-only narration, friendly and clear.
- **Style 2 — American Casual English:** relaxed English narration with General American pronunciation.

The browser's optional American-English example depends on a local `en-US` speech voice. It is only a pronunciation reference. The recording itself is your original microphone audio, not a generated or cloned voice.

## 7. What is installed and why

| Tool / library | Purpose |
| --- | --- |
| Git for Windows | Clone and update the repository |
| Node.js 24 + npm | Tailwind CSS build and frontend checks |
| Tailwind CSS 4 | Stylesheet generation, installed from package-lock.json |
| Rust 1.100.1 + Cargo | Axum/Tokio/SQLx application and tests |
| Python 3.12 + Pillow | Local video-rendering script |
| FFmpeg + ffprobe | Video/audio assembly and media inspection |
| eSpeak NG | Optional offline narration track for the video renderer; not used for your microphone recording |
| uv + Manim 0.22.1 | Optional teaching-video demo |
| PostgreSQL 17 | Optional persistent voice recording library |

The voice recorder itself uses browser MediaRecorder and does not require a separate recording library or paid voice provider.
