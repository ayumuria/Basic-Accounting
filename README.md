# Physics Ecosystem: Creator Studio

Make a short teaching video or plan a physics lesson. You can try the video example **without installing Creator Studio**.

## Objectives

By the end of this guide, you’ll be able to:

1. Create and play a short teaching video on your computer or in a browser.
2. Use Creator Studio to draft a physics lesson with one clear learning goal.
3. Find the matching worksheet resources and check the lesson before sharing it.

## Table of contents

1. **Make your first video:** [Windows](#make-your-first-video-on-windows) · [macOS](youtube-production/README.md#macos-quick-start) · [Linux](youtube-production/README.md#linux-quick-start-ubuntu-and-debian)
2. [Set up ChatGPT and check dependencies](youtube-production/README.md#set-up-chatgpt-and-choose-your-tools)
3. [Make the video in the cloud from your phone or tablet](youtube-production/README.md#make-the-video-in-the-cloud-phone-or-tablet)
4. [Run Creator Studio locally](#run-creator-studio-locally)
5. [Lesson planning resources](#lesson-planning-resources)
6. [Quality checklist before publishing](youtube-production/README.md#quality-checklist-before-publishing)
7. [Drafts and developer reference](#drafts-and-developer-reference)
8. [Conclusion](#conclusion)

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

**Next:** The [YouTube Production Starter](youtube-production/README.md) shows how to add your own voice, use the matching worksheet, and adapt the example for Mathematics, Biology, or Chemistry. You don’t need FFmpeg to make the first silent clip; install it when you’re ready to add audio.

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
- [Production playbook](docs/PRODUCTION-PLAYBOOK.md) (Indonesian): example lessons, video formats, narration, worksheets, and quality checks.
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

## Conclusion

- **Video:** You’re done with the first exercise when `SpeedTimeDemo.mp4` plays and shows **12 m** after the pause. It’s a silent practice clip.
- **Lesson draft:** You’re ready to review when the learning goal, explanation, and worksheet all test the same idea. Try a new example to check whether students can apply it.

When you’re ready to make a full lesson, [add your own voiceover and use the matching worksheet](youtube-production/README.md#2-render-the-example-and-check-it). Review the result before publishing.
