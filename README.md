# Physics Ecosystem: Creator Studio

Make a short teaching video or plan a physics lesson. You can try the video example **without installing Creator Studio**.

## Objectives

By the end of this guide, you’ll be able to:

1. Create and play a short teaching video on your computer or in a browser.
2. Use Creator Studio to draft a physics lesson with one clear learning goal.
3. Find the matching worksheet resources and check the lesson before sharing it.
4. Organise a syllabus, production spreadsheet, and voice recordings so ChatGPT can help prepare your own lesson.

## Table of contents

1. **Make your first video:** [Windows](#make-your-first-video-on-windows) · [macOS](youtube-production/README.md#macos-quick-start) · [Linux](youtube-production/README.md#linux-quick-start-ubuntu-and-debian)
2. [Set up ChatGPT and check dependencies](youtube-production/README.md#set-up-chatgpt-and-choose-your-tools)
3. [Make the video in the cloud from your phone or tablet](youtube-production/README.md#make-the-video-in-the-cloud-phone-or-tablet)
4. [Run Creator Studio locally](#run-creator-studio-locally)
5. [Lesson planning resources](#lesson-planning-resources)
6. [Quality checklist before publishing](youtube-production/README.md#quality-checklist-before-publishing)
7. [Drafts and developer reference](#drafts-and-developer-reference)
8. [Prepare your own lesson with ChatGPT](#prepare-your-own-lesson-with-chatgpt)
9. [Complete your first lesson with your own voice](#complete-your-first-lesson-with-your-own-voice)
10. [Conclusion](#conclusion)

## Make your first video on Windows

**You’ll make:** an eight-second video that uses a speed–time graph to show why a cyclist travelling at 3 m/s for 4 seconds covers 12 m.

1. **Install uv.** Open **PowerShell** from the Start menu. Paste this line, press Enter, and wait for the installation to finish.

   ```powershell
   winget install --id=astral-sh.uv -e
   ```

   Close PowerShell when it finishes. If Windows cannot find `winget`, install or update **App Installer** from the Microsoft Store, then try again.

2. **Download the example.** At the top of this repository page, select **Code → Download ZIP**. In Downloads, right-click the ZIP file and select **Extract All**. Open the extracted folder, then open `youtube-production`. You should see `speed_time_demo.py` inside.

3. **Create the video.** In that folder, click the File Explorer address bar, type `powershell`, and press Enter. Paste this line and press Enter again:

   ```powershell
   uvx --python 3.12 manim@0.22.1 -qh --fps 30 speed_time_demo.py SpeedTimeDemo
   ```

   The first run downloads Python and Manim for you. You don’t need to install them separately.

4. **Play the result.** Inside `youtube-production`, open `media → videos → speed_time_demo → 1080p30`, then play `SpeedTimeDemo.mp4`. The clip has no sound. You should see the graph, a short pause, and the answer **12 m**.

For the finished version, [record your own voice and render the full lesson](#complete-your-first-lesson-with-your-own-voice).

**Next:** The [YouTube Production Starter](youtube-production/README.md) shows how to add your own voice, use the matching worksheet, and adapt the example for Mathematics, Biology, or Chemistry. You don’t need FFmpeg to make the first silent clip; install it when you’re ready to add audio.

## Record your YouTube narration

Voice Studio now has two recording profiles: **Pure Indonesia Natural** and **American Casual English**. It records your own microphone audio and provides natural pause marks in the sample scripts. See the [two-profile voice guide](docs/VOICE-STUDIO.md) and the [Windows dependency setup](docs/DEVELOPER-SETUP-WINDOWS.md).

## Run Creator Studio locally

Creator Studio is a local prototype for planning lessons. It creates editable drafts from built-in rules. It does not use AI agents, fetch YouTube analytics, render videos, or publish them. It is separate from ScanGrade and ScanMeet and is not affiliated with vidIQ.

1. **Install the tools.** You’ll need Rust (see `rust-toolchain.toml`) and a C compiler. You only need Node.js 24 and npm if you plan to rebuild the CSS.
2. **Open the main repository folder.** Open a terminal in the folder that contains `Cargo.toml`, then run:

   ```bash
   cargo run --locked
   ```

3. **Open the app.** Visit [http://127.0.0.1:8080](http://127.0.0.1:8080). Try **Besaran Fisika dan Satuan** (Physical Quantities and Units), choose a language, and select a duration. The default is 10 minutes.
4. **Review your first draft.** Set one learning goal. Check that the script, visuals, and worksheet all support that goal. Download the student worksheet and teacher key separately. The scripts are drafts, not voice recordings.

**Keep the app on your computer.** It has no sign-in or role-based access controls. Don’t expose it to the internet.

## Lesson planning resources

- [Syllabus references](docs/SYLLABUS-REFERENCES.md) and [topic and section map](docs/SYLLABUS-MAP.md): Cambridge, the Indonesian national curriculum, IB, CSCA, and OSN 2026.
- [Learning depth guide](docs/LEARNING-DEPTH.md) and [syllabus autocomplete](docs/SYLLABUS-AUTOCOMPLETE.md): choose the right level, learning goal, and command word. The depth guide is a teaching aid, not an official glossary.
- [Production playbook](docs/PRODUCTION-PLAYBOOK.md): example lessons, video formats, narration, worksheets, and quality checks.
- [Subscribe and Bell Brand Kit](brand-kit/subscribe/README.md): palettes, icons, and overlays for Physics, Math, and PlayLab.

For a draft you plan to publish, check the concept, audio, captions, and timing. Give learners time to try a question before you show the answer, then check whether they can apply the same idea to a new problem. Distinguish official practical assessments from enrichment. The CSCA and TKA examples are not official practical exam components.

## Drafts and developer reference

<details>
<summary>Manage, save, and back up drafts</summary>

Creator Studio keeps one draft per combination of settings. Saved draft badges are separate from the progress checklist, which stays in the same browser. Use **Edit → Save changes** to refresh an older draft.

In **Saved Plans**, choose **Export JSON** to make a backup you can import, or **Export Markdown** to make a readable copy. **Import JSON** shows a preview first. Choose **Save imported draft** to save it. Imports don’t carry over IDs, publication status, or browser checklist flags. If the draft already exists, choose **Open existing draft**. Keep backups private because they may contain answer keys.

By default, the app stores up to 100 drafts in memory. To keep drafts after restarting, set `CREATOR_LOCAL_DRAFTS` to an absolute JSON file path in a private, writable folder. Run one app instance per file. The setting is ignored if `DATABASE_URL` is set.

</details>

<details>
<summary>Developer setup: frontend, PostgreSQL, vidIQ, and local API</summary>

### Rebuild the frontend and run checks

```bash
npm ci --ignore-scripts
npm run css:build
cargo fmt --check
cargo test --locked
```

### Optional PostgreSQL storage

Use an empty database dedicated to Physics Ecosystem. Set `DATABASE_URL` in your local environment only. If the connection or migrations fail, startup stops rather than falling back to memory. Do not reuse a ScanGrade, ScanMeet, or production database. For a remote database, connect over an encrypted private connection and keep the app bound to localhost.

```bash
# Example: dedicated local database with development authentication configured.
DATABASE_URL=postgresql://localhost/physics_ecosystem cargo run --locked

# Run only against an empty, disposable test database.
TEST_DATABASE_URL=postgresql://localhost/physics_ecosystem_test cargo test --locked postgres_crud -- --ignored
```

### Optional vidIQ connection check

**Local (default)** mode does not contact vidIQ. If you have an MCP API key, **vidIQ → Check connection and credits** checks your connection and balance without using credits. Draft generation remains local. The adapter does not upload or publish videos or call paid services.

Follow [vidIQ’s MCP setup guide](https://support.vidiq.com/en/articles/15082430-vidiq-mcp) to create or revoke an API key. It is separate from your credit balance and any ChatGPT OAuth token. Run the following once in the shell of the user running Creator Studio (inside WSL if you run Studio there). The key is entered at a hidden prompt.

```bash
(
  set -eu
  umask 077
  dir="$HOME/.config/physics-ecosystem"
  mkdir -p "$dir"
  chmod 700 "$dir"
  tmp="$(mktemp "$dir/.vidiq.XXXXXX")"
  trap 'rm -f -- "$tmp"' EXIT
  read -rsp 'vidIQ MCP API key: ' key </dev/tty
  printf '\n'
  test -n "$key"
  printf '%s\n' "$key" > "$tmp"
  unset key
  mv -f -- "$tmp" "$dir/vidiq.key"
)
```

Creator Studio reads the private file when you click the check button, so no restart is needed. The key is not stored in the repository, draft JSON, or browser. To disconnect locally, remove `~/.config/physics-ecosystem/vidiq.key`. To invalidate the key, revoke it in vidIQ.

### Local API

| Endpoint | What it does |
| --- | --- |
| `GET /health` | Checks that the app is running; does not check dependencies. |
| `GET /api/learning-depth` | Lists the three learning depth levels for each syllabus. |
| `GET /api/syllabi` | Lists syllabus topics and sections, including TKA Physics and CSCA Physics. |
| `GET /api/catalog` | Returns a sample chapter with English and Indonesian videos and channel destinations. It does not grant publishing access. |
| `POST /api/plans` | Creates a draft. See the sample request below. |
| `POST /api/plans/import-preview` | Validates and previews a version 1 JSON backup without saving it. |
| `GET /api/plans` | Lists the 100 most recent drafts. |
| `GET /api/plans/{id}` | Reads a draft. |
| `PUT /api/plans/{id}` | Regenerates a draft using the same request shape as create. |
| `DELETE /api/plans/{id}` | Deletes a draft. |
| `POST /api/vidiq/balance` | Checks the optional vidIQ credit balance from localhost. Requires the `X-Creator-vidIQ: balance` header. |

```json
{"topic":"Besaran Fisika dan Satuan","language":"id"}
```

Use `id` for Indonesian or `en` for English. The optional `brief` can include `duration_seconds` (300, 600, or 900), `angle` (`prediction`, `demonstration`, or `misconception`), `audience`, `objective`, `depth` (`basic`, `intermediate`, or `advanced`), and references such as `chapter_id` or `syllabus_section_id`. Existing drafts and requests without a `brief` are still supported.

See the [Creator Studio integration roadmap](docs/CREATOR-AGENTS.md) for planned work. No Google, vidIQ, or AI service keys are required to try the local app.

</details>

## Prepare your own lesson with ChatGPT

Use this workflow after the silent demo plays. You’ll organise the sources, map one learning objective, record your own voice, and prepare files for a first render. You can do the planning in a browser and record on your phone.

### 1. Make one private folder for the lesson

Create the folders below on your computer or in a private Google Drive folder. Use a lesson ID such as `PHY-001` in your spreadsheet and filenames so you can match each file to the right lesson.

```text
PHY-001/
  01-syllabus/       Official PDF and a short source note
  02-plan/           Lesson brief, script, and storyboard
  03-audio-private/  Original recordings and selected takes
  04-visuals/        Original diagrams, graphs, and asset credits
  05-output/         Preview MP4, captions, thumbnail, and student worksheet
  06-teacher-private/ Answer key and marking guidance
```

Keep the official PDF as received. In the source note, record the issuer, official URL, subject or programme, syllabus code, edition or exam years, and the relevant page, section, and objective code. If a PDF is scanned, compare any extracted text with the original page, especially equations, graphs, and subscripts. Mark an objective **Not verified** if you cannot match it to the source. Keep restricted PDFs, recordings, student information, and teacher keys out of public GitHub folders. Share reviewed student files individually rather than opening the parent folder.

### 2. Set up the production spreadsheet

Create a Google Sheet with two tabs, **Sources** and **Lessons**. Paste each tab-separated header into cell A1 of its tab. Freeze the first row, turn on filtering, and enter one row per source or lesson.

**Sources**

```text
Source ID	Authority	Subject and syllabus code	Edition or exam years	Level or tier	Official URL	Private file link	Page or section	Objective code	Verification
```

**Lessons**

```text
Lesson ID	Source ID	Objective code	Audience	Lesson language	Learning objective	Original example	Audio file and take	Student worksheet	Private answer key	Preview link	QC status	Public URL
```

Give the official PDF a source ID such as `SRC-001`. In the `PHY-001` lesson row, enter `SRC-001`, the verified objective code, the audience, and the language. Write one measurable objective, such as **Calculate distance from the area under a speed–time graph**. Use new example data you can check yourself. Track status as **Draft → Ready to render → In review → Ready to publish → Published**. Update the same row as the lesson progresses. Don’t fill in the public URL until the video has actually been published and tested without signing in. Keep the working spreadsheet private if it contains links to restricted material.

### 3. Record your own voice

1. Write a short narration first. Mark where the opening, example, thinking pause, and recap start. Read it aloud once before recording.
2. Use your phone’s voice recorder or a computer recording app. Record a 10–15 second test in a quiet room with the microphone about 15–20 cm away and slightly to one side. Play the test back with headphones to check for echo, clipping, background noise, and clear pronunciation.
3. Record one take per scene at a natural pace. Leave brief silence before and after each take. Say the numbers and units aloud, pause between ideas, and record without background music. Keep the originals private. Name each take, for example `PHY-001-S02-take01.m4a`. Use WAV if available; M4A is fine for a raw take.
4. Listen to the selected takes from beginning to end. Record their filenames and durations in your plan. Time the scene to the finished recording instead of speeding up the voice to fit. Use the original recording as narration; a voice clone is not required. See the [voice recording guide](docs/VOICE-STUDIO.md) or the [FFmpeg voiceover example](youtube-production/README.md#2-render-the-example-and-check-it).

**Read-aloud test:** “A cyclist travels at three metres per second for four seconds. / How far does the cyclist travel? // The area under the graph is twelve metres.” Pause at the slashes; don’t read them aloud.

### 4. Give ChatGPT a complete production brief

Start a private chat or project. Provide only the permitted syllabus excerpt or PDF pages, the relevant spreadsheet row, the lesson language, and any original example or diagram. If ChatGPT cannot open a link, paste the approved excerpt, page reference, and row directly. You don’t need to share raw voice files to plan the lesson; the script and measured take durations are enough. Replace the bracketed fields in this prompt:

> Help me produce lesson [lesson ID] for [audience] in [lesson language]. Use [syllabus code, edition, page or section, and objective code] and the supplied excerpt as the source of scope. Explain any mismatch before drafting; do not guess a syllabus code or invent evidence. Use one measurable objective and an original worked example with checked numbers, units, and diagrams. Start the video by stating the objective, pause for a practice question, and finish by answering the objective.
>
> First give me a narration script and a scene-by-scene storyboard. I’ll record my own voice and send you the take durations. Then align the visuals and draft captions to those recordings. Provide runnable Manim source for a 1920 × 1080, 30 fps preview, a student worksheet with a new example, and a separate teacher key with reasoning and marks. Include a proposed title and description in the lesson language. List anything that still needs verification. Do not upload or publish anything.

### 5. Render and review before sharing

Mark the row **Ready to render** once the objective and source are verified, the script and worksheet test the same skill, and the chosen recordings and visual assets are ready. Render on your computer or adapt a copy of the [Colab example](youtube-production/README.md#make-the-video-in-the-cloud-phone-or-tablet). The stock notebook renders the demo only; it does not turn a ChatGPT prompt into a finished video. Play the preview all the way through on a phone. Check the calculations, labels, captions, audio, and any private information that might appear. Verify student materials separately from the teacher key. Follow the [publishing checklist](youtube-production/README.md#quality-checklist-before-publishing) before releasing anything, and test the exact public video link before adding a QR code to the student release.

## Complete your first lesson with your own voice

**Finish line:** `first-own-voice-lesson.mp4` plays in Full HD with your own narration, a speed–time graph, a thinking pause, the worked answer **12 m**, and a follow-up problem. There is no synthetic voice or background music. The worksheet and teacher answer stay separate.

### Run the project from your browser

1. Play the silent quick-start clip first. Then open the [Own-Voice Lesson notebook in Colab](https://colab.research.google.com/github/sugeng-riyanto/Physics-Ecosystem/blob/main/youtube-production/own_voice_lesson_colab.ipynb). Use a standard CPU runtime.
2. Record the four English lines printed in the notebook. Keep your original file extensions. Name the takes **01-opening**, **02-predict**, **03-explain**, and **04-practice** (for example, `01-opening.m4a`). Listen to each take before uploading. You do not need to record the thinking pause; the renderer inserts it.
3. Run the cells in order: **Install → Upload the four takes → Render and play → Download**. The notebook reads only the selected takes from its temporary cloud runtime. It does not mount Drive, connect to a voice service, or publish your video. Use the local route below if you prefer not to send audio to Colab.
4. Download `first-own-voice-lesson.mp4` and the draft SRT captions before ending the session. Review the SRT against your recording; if you changed the wording, edit the captions too. Try the [matching worksheet](youtube-production/README.md#3-pair-the-animation-with-a-worksheet) on a new example.

**Local route:** Follow your operating system's [dependency instructions](youtube-production/README.md#notes-for-all-three-systems). Install FFmpeg and ffprobe, and make sure Python and `uv` are available to that Python environment (`python -m pip install uv`). From the downloaded `youtube-production` folder, run `python own_voice_lesson.py "/path/to/private-lesson-folder"`. On Windows, use `py` in place of `python` if that is how you normally start Python. The folder must contain the same four takes. The script writes the MP4 and SRT there. Keep this folder outside your Git checkout so the intermediate audio cannot be committed by mistake.

### Checklist: how to know it worked

| Stage | Pass when… | If it doesn’t pass |
| --- | --- | --- |
| ☐ Setup | Colab's Install cell completes, or the silent demo runs locally and shows **12 m**. | Rerun installation after a runtime reset. Locally, check the folder, Python, Manim dependencies, and FFmpeg. |
| ☐ Scope and plan | The spreadsheet links one lesson ID to a verified source page and a measurable objective. | Open the original PDF and check the edition, level, page, and objective before proceeding. |
| ☐ Original recordings | All four correctly named takes open, and every word is clear in **your own voice**. | Rename or re-record the affected take; keep its real file extension. |
| ☐ Technical export | The output is 1920 × 1080 at 30 fps, with one video stream and one stereo audio stream. It plays from start to finish. | Read the render error first. Check for unreadable or missing takes, then rerun that step. |
| ☐ Timing and captions | The prediction pause comes before the answer; the graph and captions match what you say. The last word is audible. | Review the take order, edit draft caption text and timing, or record the one take again. |
| ☐ Teaching and phone check | The axes show speed in m/s and time in s. The worked example gives **12 m**, and the new example gives **10 m**. Labels are readable on a phone. | Check the area calculation and axes, simplify crowded visuals, then play the exported file again. |
| ☐ Ready to share | The student worksheet contains no answer key or private information. The preview has been reviewed before anything goes public. | Keep the draft private until concept, rights, audience settings, and access checks are complete. |

## Conclusion

- **Video:** You’re done with the first exercise when `SpeedTimeDemo.mp4` plays and shows **12 m** after the pause. It’s a silent practice clip.
- **Lesson draft:** You’re ready to review when the learning goal, explanation, and worksheet all test the same idea. Try a new example to check whether students can apply it.

- **Finished lesson:** [Render the own-voice version](#complete-your-first-lesson-with-your-own-voice) and complete the checklist before sharing.
