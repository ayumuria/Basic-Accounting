# Record a voice sample for Physics Ecosystem

Open **Voice Studio** from Creator Studio, or visit `http://127.0.0.1:18081/voice-studio` in Chrome or Edge on the computer running the app. Select a language and style, then select **Start recording** (**Mulai rekam** in the Indonesian interface). Allow microphone access. Camera access is not requested. Wait for the countdown, leave about one second of silence, and read the sample. Select **Stop** (**Berhenti**) and wait for the local save message (**Tersimpan di database lokal**). Then play the preview or download a copy.

## Record eight takes

Record each style in both English and Bahasa Indonesia. Start with **Relaxed** (**Santai**), then try **Energetic** (**Semangat**), **Professional** (**Profesional**), and **Formal**. Use Relaxed for everyday narration, Energetic for openings or predictions, Professional for concept explanations, and Formal for methods and conclusions. Use the same physics topic in each take so you can compare pacing and expression.

- Choose a quiet room. Keep the microphone steady, roughly 15–20 cm from your mouth and slightly to one side. Record without background music, reverb, or a noise gate.
- `/` marks a short pause; `//` marks a longer beat. Do not read the symbols aloud. Capital letters in the pronunciation guide mark syllable stress.
- Read the original English line in your own voice. The Indonesian phonetic guide is approximate. Slow down on unfamiliar sounds, not the whole sentence. Practise the *th* sounds in *think* and *this* and an unrolled English *r*. The word button uses a local en-US voice if the browser provides one.
- Completed recordings are saved to local PostgreSQL when configured. If the database is unavailable, download the recording before closing the tab. Nothing is uploaded to a voice provider or to YouTube. Each take is limited to three minutes.

You can use the original recording as narration without cloning it. Before sending a sample to a provider to create or update a voice model, obtain separate approval. No similarity score is promised. Listen for tone, articulation, rhythm, and natural phrasing.

## Local storage

Set `VOICE_DATABASE_URL` to a separate PostgreSQL database owned by the app user. Its migrations run automatically and are separate from the draft database. Use a private Unix socket or private network. The current single-user prototype runs on loopback and has no login. Do not expose it through a public reverse proxy. The library limits are 100 recordings, 8 MiB per recording, and 160 MiB of audio in total. Short audio files and metadata are saved together in one PostgreSQL transaction. Use `pg_dump` and test a restore before moving the database. For a multi-user VPS, add authentication, enforce access per owner, and consider private file storage as audio volume grows.

From the home page, open **Voice Library** to add WAV, WEBM, OGG, or M4A files, play or download them, edit metadata, or remove an entry. Removing an entry does not erase the original archive. General American is a pronunciation target for English narration; it does not change the original sample. Git ignores `local-voice/`. Do not upload it to the public repository.
