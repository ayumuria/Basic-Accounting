# Voice Studio · Two YouTube Narration Profiles

Open **Voice Studio** from Creator Studio, or visit `http://127.0.0.1:18081/voice-studio` in Chrome or Edge on the computer running the app. Choose one of the two profiles, allow microphone access, and record your own voice. Camera access is not requested.

## Profile 1 — Pure Indonesian Natural

- Language: Indonesian only.
- Delivery: relaxed, clear, friendly, and conversational.
- Use natural Indonesian phrasing. Avoid unnecessary English filler or forced announcer-style delivery.
- Follow the pause marks: `/` is a short pause (about 0.4–0.6 seconds); `//` is a longer beat (about 0.8–1.2 seconds).

## Profile 2 — American Casual English

- Language: English, with General American pronunciation as the target.
- Delivery: relaxed conversational American English, like a friendly YouTube educator.
- Keep the accent comfortable and authentic; do not exaggerate it.
- Link words naturally, keep important accounting terms clear, and allow a little breathing room after key ideas.
- The browser's local en-US speech voice is only an optional pronunciation example. It is not the saved recording and may not be available on every computer.

## Recording guidance

1. Choose a quiet room. Keep the microphone steady, roughly 15–20 cm from your mouth and slightly to one side.
2. Record without background music, reverb, or a noise gate. Keep about one second of silence at the beginning and end.
3. Speak to one viewer, not to a large hall. Let the sentence finish before starting the next one.
4. If you make a mistake, pause and repeat the sentence. Do not rush to fix it mid-sentence.
5. Each take is limited to three minutes. Play the preview and download a backup before closing the tab.

The recorder stores the original microphone audio. It does not clone, imitate, or synthesize a person's voice. The optional browser pronunciation example uses a local en-US system voice; it does not replace your recording.

## Local storage and privacy

Completed recordings are saved to local PostgreSQL when `VOICE_DATABASE_URL` is configured. If the database is unavailable, download the recording before closing the tab. Nothing is uploaded to a voice provider or to YouTube. The library limits are 100 recordings, 8 MiB per recording, and 160 MiB of audio in total.

The current single-user prototype has no login. Keep it on localhost and do not expose it through a public reverse proxy. Do not upload private voice files to the public repository. Back up the local PostgreSQL database separately.
